from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import sys
import time
from typing import Iterable, Mapping, Sequence


class SatStatus(Enum):

    SAT = "SAT"
    UNSAT = "UNSAT"
    TIMEOUT = "TIMEOUT"


@dataclass(frozen=True)
class SolveStats:

    decisions: int = 0
    conflicts: int = 0
    propagations: int = 0
    backtracks: int = 0
    runtime_seconds: float = 0.0

    def __add__(self, other: SolveStats) -> SolveStats:

        return SolveStats(
            decisions=self.decisions + other.decisions,
            conflicts=self.conflicts + other.conflicts,
            propagations=self.propagations + other.propagations,
            backtracks=self.backtracks + other.backtracks,
            runtime_seconds=self.runtime_seconds + other.runtime_seconds,
        )


@dataclass(frozen=True)
class SolveResult:

    status: SatStatus
    model: Mapping[int, bool] | None = None
    stats: SolveStats = SolveStats()

    @property
    def is_sat(self) -> bool:
        return self.status is SatStatus.SAT

    @property
    def is_unsat(self) -> bool:
        return self.status is SatStatus.UNSAT

    @property
    def is_timeout(self) -> bool:
        return self.status is SatStatus.TIMEOUT


class DPLLSolver:


    def __init__(
        self,
        clauses: Iterable[Sequence[int]],
        num_vars: int,
        decision_vars: Iterable[int] | None = None,
    ) -> None:


        self._num_vars = num_vars


        self._clauses: list[list[int]] = []
        self._assign: list[int] = [0] * (num_vars + 1)
        self._trail: list[int] = []
        self._propagations = 0
        self._decisions = 0
        self._conflicts = 0
        self._backtracks = 0


        self._order = self._build_order(decision_vars)
        self._root_ok = True


        root_units: list[int] = []
        for raw in clauses:
            clause = self._normalise(raw)
            if clause is None:
                continue
            if not clause:
                self._root_ok = False
            elif len(clause) == 1:
                root_units.append(clause[0])
            else:
                self._clauses.append(clause)


        if self._root_ok:
            self._root_ok = all(self._enqueue(u) for u in root_units) and self._propagate()
        self._root_len = len(self._trail)

    def _check_literal(self, lit: object) -> int:

        if type(lit) is not int or lit == 0 or abs(lit) > self._num_vars:
            raise ValueError(
                f"Invalid literal {lit!r}: expected a non-zero int with |lit| <= {self._num_vars}"
            )
        return lit

    def _normalise(self, raw: Sequence[int]) -> list[int] | None:

        seen: set[int] = set()
        unique: list[int] = []
        for lit in raw:
            self._check_literal(lit)
            if -lit in seen:
                return None
            if lit not in seen:
                seen.add(lit)
                unique.append(lit)
        return unique

    def _build_order(self, decision_vars: Iterable[int] | None) -> list[int]:

        first: list[int] = []
        taken: set[int] = set()
        for v in decision_vars or ():
            self._check_literal(v)
            if v < 0:
                raise ValueError(f"decision_vars must be positive variables, got {v}")
            if v not in taken:
                taken.add(v)
                first.append(v)
        return first + [v for v in range(1, self._num_vars + 1) if v not in taken]

    def _value(self, lit: int) -> int:

        v = self._assign[abs(lit)]
        if lit > 0:
            return v
        else:
            return -v

    def _enqueue(self, lit: int) -> bool:

        val = self._value(lit)
        if val == 1:
            return True
        if val == -1:
            return False
        self._assign[abs(lit)] = 1 if lit > 0 else -1
        self._trail.append(lit)
        self._propagations += 1
        return True

    def _undo_to(self, trail_len: int) -> None:

        trail, assign = self._trail, self._assign
        while len(trail) > trail_len:
            lit = trail.pop()
            assign[abs(lit)] = 0

    def _propagate(self) -> bool:

        changed = True
        while changed:
            changed = False
            for clause in self._clauses:
                unassigned = 0
                last_free = 0
                satisfied = False
                for lit in clause:
                    val = self._value(lit)
                    if val == 1:
                        satisfied = True
                        break
                    if val == 0:
                        unassigned += 1
                        last_free = lit
                if satisfied:
                    continue
                if unassigned == 0:
                    return False
                if unassigned == 1:
                    self._enqueue(last_free)
                    changed = True
        return True

    def _pick_branch_var(self) -> int:

        assign = self._assign
        for v in self._order:
            if assign[v] == 0:
                return v
        return 0

    def solve(
        self,
        assumptions: Sequence[int] = (),
        *,
        deadline: float | None = None,
    ) -> SolveResult:

        assumptions = tuple(self._check_literal(a) for a in assumptions)
        if not self._root_ok:
            return SolveResult(SatStatus.UNSAT, None, SolveStats())
        if deadline is not None and time.monotonic() > deadline:
            return SolveResult(SatStatus.TIMEOUT, None, SolveStats())

        self._decisions = self._conflicts = self._backtracks = 0
        start_props = self._propagations
        start_time = time.perf_counter()
        status = SatStatus.UNSAT
        model: dict[int, bool] | None = None


        old_limit = sys.getrecursionlimit()
        sys.setrecursionlimit(max(old_limit, self._num_vars + 100))
        try:

            if all(self._enqueue(a) for a in assumptions) and self._propagate():
                status = self._dpll(deadline)
                if status is SatStatus.SAT:
                    model = {v: self._assign[v] == 1 for v in range(1, self._num_vars + 1)}
        finally:
            sys.setrecursionlimit(old_limit)
            self._undo_to(self._root_len)

        stats = SolveStats(
            decisions=self._decisions,
            conflicts=self._conflicts,
            propagations=self._propagations - start_props,
            backtracks=self._backtracks,
            runtime_seconds=time.perf_counter() - start_time,
        )
        return SolveResult(status, model, stats)

    def _dpll(self, deadline: float | None) -> SatStatus:

        if deadline is not None and time.monotonic() > deadline:
            return SatStatus.TIMEOUT


        var = self._pick_branch_var()
        if var == 0:
            return SatStatus.SAT

        self._decisions += 1
        mark = len(self._trail)
        for lit in (-var, var):
            self._enqueue(lit)
            if self._propagate():
                status = self._dpll(deadline)
                if status is not SatStatus.UNSAT:
                    return status
            else:
                self._conflicts += 1
            self._undo_to(mark)
            self._backtracks += 1
        return SatStatus.UNSAT


def solve_cnf(
    clauses: Iterable[Sequence[int]],
    num_vars: int,
    assumptions: Sequence[int] = (),
    *,
    decision_vars: Iterable[int] | None = None,
    deadline: float | None = None,
) -> SolveResult:

    return DPLLSolver(clauses, num_vars, decision_vars=decision_vars).solve(
        assumptions, deadline=deadline
    )
