from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from common.types import ReasoningStatus


class GriductiveError(Exception):
    pass


class PuzzleError(GriductiveError):
    pass


class ClueError(PuzzleError):
    pass


class GameNotLoadedError(GriductiveError):
    pass


class InvalidActionError(GriductiveError):
    pass


class AlreadyRevealedError(InvalidActionError):
    pass


class ClassifierUnavailableError(GriductiveError):
    pass


class StaleStateError(GriductiveError):
    pass


class ReferenceMismatchError(GriductiveError):
    pass


class ReasoningFailure(GriductiveError):


    def __init__(self, status: ReasoningStatus, message: str = "") -> None:
        self.status = status
        self.message = message
        super().__init__(f"Reasoning failure [{status.value}]: {message}" if message else f"Reasoning failure [{status.value}]")
