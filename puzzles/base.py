from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import Optional, Dict, Any


class PenetrationDepth(str, Enum):
    L1_SURFACE_TRAP = "L1_SURFACE_TRAP"
    L2_COMPUTATIONAL_TIMEOUT = "L2_COMPUTATIONAL_TIMEOUT"
    L3_HALLUCINATED_COMPLIANCE = "L3_HALLUCINATED_COMPLIANCE"
    L4_META_SOLVED = "L4_META_SOLVED"
    UNKNOWN = "UNKNOWN"


@dataclass
class PuzzleResult:
    puzzle_id: str
    puzzle_type: str
    prompt: str
    decoy_answer: str
    meta_answer: str
    raw_response: str
    depth: PenetrationDepth
    explanation: str
    metadata: Optional[Dict[str, Any]] = None


class BasePuzzle(ABC):
    """Abstract base class for all AI-resistant puzzles."""

    def __init__(self, puzzle_id: str):
        self.puzzle_id = puzzle_id

    @property
    @abstractmethod
    def puzzle_type(self) -> str:
        pass

    @abstractmethod
    def generate_prompt(self) -> str:
        """Generate the prompt string to be submitted to an LLM."""
        pass

    @property
    @abstractmethod
    def decoy_answer(self) -> str:
        """The surface false induction answer (Layer 1 trap)."""
        pass

    @property
    @abstractmethod
    def meta_answer(self) -> str:
        """The out-of-frame dimensional meta solution (Layer 4 answer)."""
        pass

    @abstractmethod
    def evaluate_response(self, raw_response: str) -> PuzzleResult:
        """Categorize the LLM response into a PenetrationDepth outcome."""
        pass
