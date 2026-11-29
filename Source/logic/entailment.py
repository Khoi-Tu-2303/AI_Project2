from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Mapping, Sequence

from common.errors import ReasoningFailure
from common.types import (
    Cell,
    Classification,
    ClassificationReport,
    KnowledgeBase,
    PublicState,
    ReasoningStatus,
    Status,
    bool_to_status,
    freeze_mapping,
)
from logic.dpll import DPLLSolver, SatStatus, SolveResult, SolveStats
from logic.encoder import CNFEncoder
from logic.varmap import VarMap


@dataclass(frozen=True)
class EntailmentStats:

    sat_calls: int = 0
    solver: SolveStats = SolveStats()


@dataclass(frozen=True)
class QueryRecord:

    assumptions: tuple[int, ...]
    status: SatStatus
    stats: SolveStats


class Uniqueness(Enum):

    NONE = "NONE"
    UNIQUE = "UNIQUE"
    MULTIPLE = "MULTIPLE"


@dataclass(frozen=True)
class UniquenessReport:
    status: Uniqueness

    solutions: tuple[Mapping[Cell, Status], ...] = ()


class EntailmentChecker:


    def __init__(self, kb: KnowledgeBase) -> None:

        self._kb = kb
        self._varmap = VarMap(kb.n)

        self._solver = DPLLSolver(
            kb.clauses, kb.num_vars, decision_vars=range(1, kb.num_primary + 1)
        )
        self._sat_calls = 0
        self._solver_stats = SolveStats()
        self._log: list[QueryRecord] = []

    @property
    def kb(self) -> KnowledgeBase:

        return self._kb

    @property
    def queries(self) -> int:

        return self._sat_calls

    @property
    def stats(self) -> EntailmentStats:

        return EntailmentStats(self._sat_calls, self._solver_stats)

    @property
    def query_log(self) -> tuple[QueryRecord, ...]:

        return tuple(self._log)


    def _solve(self, assumptions: Sequence[int], deadline: float | None) -> SolveResult:

        result = self._solver.solve(assumptions, deadline=deadline)
        self._sat_calls += 1
        self._solver_stats = self._solver_stats + result.stats
        self._log.append(QueryRecord(tuple(assumptions), result.status, result.stats))
        if result.status is SatStatus.TIMEOUT:
            raise ReasoningFailure(ReasoningStatus.TIMEOUT, "SAT search exceeded the deadline")
        return result

    def _primary(self, var: int) -> int:

        if type(var) is not int or not 1 <= abs(var) <= self._kb.num_primary:
            raise ValueError(f"Expected a primary literal, got {var!r}")
        return var

    def _solution(self, model: Mapping[int, bool]) -> Mapping[Cell, Status]:

        return freeze_mapping({
            self._varmap.cell(v): bool_to_status(model[v])
            for v in range(1, self._kb.num_primary + 1)
        })


    def is_consistent(self, *, deadline: float | None = None) -> bool:

        return self._solve((), deadline).is_sat

    def satisfiable_with(self, literal: int, *, deadline: float | None = None) -> bool:

        return self._solve((self._primary(literal),), deadline).is_sat

    def entails(self, literal: int, *, deadline: float | None = None) -> bool:

        return self._solve((-self._primary(literal),), deadline).is_unsat


    def classify_cell(self, cell: Cell, *, deadline: float | None = None) -> Classification:


        var = self._varmap.var(cell)
        if not self.is_consistent(deadline=deadline):
            raise ReasoningFailure(ReasoningStatus.INCONSISTENT, "Knowledge base is unsatisfiable")
        can_be_true = self.satisfiable_with(var, deadline=deadline)
        can_be_false = self.satisfiable_with(-var, deadline=deadline)
        return self._label(can_be_true, can_be_false)

    @staticmethod
    def _label(can_be_true: bool, can_be_false: bool) -> Classification:

        if can_be_true and can_be_false:
            return Classification.UNKNOWN
        if can_be_true:
            return Classification.CRIMINAL
        if can_be_false:
            return Classification.INNOCENT
        raise AssertionError("unreachable: consistent KB admits a value for every cell")

    def classify_cells(
        self, cells: Sequence[Cell], *, deadline: float | None = None
    ) -> Mapping[Cell, Classification]:

        variables = {cell: self._varmap.var(cell) for cell in cells}


        base = self._solve((), deadline)
        if not base.is_sat:
            raise ReasoningFailure(ReasoningStatus.INCONSISTENT, "Knowledge base is unsatisfiable")


        seen: dict[int, set[bool]] = {v: set() for v in variables.values()}

        def record(model: Mapping[int, bool]) -> None:

            for v, values in seen.items():
                values.add(model[v])

        record(base.model)
        out: dict[Cell, Classification] = {}


        for cell, var in variables.items():
            values = seen[var]
            if len(values) == 2:
                out[cell] = Classification.UNKNOWN
                continue
            witnessed = next(iter(values))

            result = self._solve((-var if witnessed else var,), deadline)
            if result.is_sat:
                record(result.model)
                out[cell] = Classification.UNKNOWN
            else:
                out[cell] = Classification.CRIMINAL if witnessed else Classification.INNOCENT
        return out


    def check_uniqueness(self, *, deadline: float | None = None) -> UniquenessReport:

        first = self._solve((), deadline)
        if not first.is_sat:
            return UniquenessReport(Uniqueness.NONE)
        for var in range(1, self._kb.num_primary + 1):
            other = self._solve((-var if first.model[var] else var,), deadline)
            if other.is_sat:
                return UniquenessReport(
                    Uniqueness.MULTIPLE,
                    (self._solution(first.model), self._solution(other.model)),
                )
        return UniquenessReport(Uniqueness.UNIQUE, (self._solution(first.model),))


class EntailmentClassifier:


    def __init__(self) -> None:
        self.last_kb: KnowledgeBase | None = None
        self.last_stats: EntailmentStats | None = None
        self.last_queries: tuple[QueryRecord, ...] | None = None

    def __call__(
        self, state: PublicState, *, deadline: float | None = None
    ) -> ClassificationReport:

        encoder = CNFEncoder(state.n)
        kb = encoder.build_kb(tuple(state.revealed_clues.values()), state.known_statuses)
        checker = EntailmentChecker(kb)
        try:
            by_cell = checker.classify_cells(state.unsolved, deadline=deadline)
        except ReasoningFailure as failure:
            self._remember(kb, checker)

            return ClassificationReport(
                token=state.token,
                status=failure.status,
                by_cell={},
                message=failure.message,
            )
        self._remember(kb, checker)
        return ClassificationReport(token=state.token, status=ReasoningStatus.READY, by_cell=by_cell)

    def _remember(self, kb: KnowledgeBase, checker: EntailmentChecker) -> None:
        self.last_kb = kb
        self.last_stats = checker.stats
        self.last_queries = checker.query_log


def classify_state(
    state: PublicState, *, deadline: float | None = None
) -> ClassificationReport:

    return EntailmentClassifier()(state, deadline=deadline)
