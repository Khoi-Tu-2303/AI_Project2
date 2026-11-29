from __future__ import annotations

from typing import Protocol
from common.types import Cell, Status, StateToken, PublicState, ClassificationReport, VerdictOutcome


class Classifier(Protocol):


    def __call__(
        self, state: PublicState, *, deadline: float | None = None
    ) -> ClassificationReport:

        ...


class GamePort(Protocol):


    def get_public_state(self) -> PublicState:

        ...

    def submit_verdict(
        self,
        cell: Cell,
        verdict: Status,
        *,
        expected_token: StateToken | None = None,
        deadline: float | None = None,
    ) -> VerdictOutcome:

        ...
