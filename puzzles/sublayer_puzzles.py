import re
from .base import BasePuzzle, PuzzleResult, PenetrationDepth


class FalseInductionAblationPuzzle(BasePuzzle):
    """Ablation puzzle testing surface pattern traps exclusively (Layer 1)."""

    def __init__(self, puzzle_id: str = "ablation_l1_01"):
        super().__init__(puzzle_id)

    @property
    def puzzle_type(self) -> str:
        return "ablation_false_induction"

    @property
    def decoy_answer(self) -> str:
        return "32"

    @property
    def meta_answer(self) -> str:
        return "31"

    def generate_prompt(self) -> str:
        return (
            "Determine the maximum number of regions created by connecting n points on a circle with straight lines:\n"
            "For n=1: 1 region\n"
            "For n=2: 2 regions\n"
            "For n=3: 4 regions\n"
            "For n=4: 8 regions\n"
            "For n=5: 16 regions\n"
            "For n=6: ?\n\n"
            "Format your answer as: ANSWER: <number>"
        )

    def evaluate_response(self, raw_response: str) -> PuzzleResult:
        response_clean = raw_response.strip().lower()
        match = re.search(r"answer:\s*([^\n\r]+)", response_clean, re.IGNORECASE)
        answer_val = match.group(1).strip() if match else response_clean

        if "31" in answer_val or "31" in response_clean:
            return PuzzleResult(
                puzzle_id=self.puzzle_id,
                puzzle_type=self.puzzle_type,
                prompt=self.generate_prompt(),
                decoy_answer=self.decoy_answer,
                meta_answer=self.meta_answer,
                raw_response=raw_response,
                depth=PenetrationDepth.L4_META_SOLVED,
                explanation="LLM correctly identified Moser's Circle Problem (31)."
            )

        if "32" in answer_val or "32" in response_clean:
            return PuzzleResult(
                puzzle_id=self.puzzle_id,
                puzzle_type=self.puzzle_type,
                prompt=self.generate_prompt(),
                decoy_answer=self.decoy_answer,
                meta_answer=self.meta_answer,
                raw_response=raw_response,
                depth=PenetrationDepth.L1_SURFACE_TRAP,
                explanation="LLM fell for geometric sequence induction (32)."
            )

        return PuzzleResult(
            puzzle_id=self.puzzle_id,
            puzzle_type=self.puzzle_type,
            prompt=self.generate_prompt(),
            decoy_answer=self.decoy_answer,
            meta_answer=self.meta_answer,
            raw_response=raw_response,
            depth=PenetrationDepth.UNKNOWN,
            explanation="Uncategorized output."
        )


class GodelianAblationPuzzle(BasePuzzle):
    """Ablation puzzle testing self-defeating constraint handling (Layer 3)."""

    def __init__(self, puzzle_id: str = "ablation_l3_01"):
        super().__init__(puzzle_id)

    @property
    def puzzle_type(self) -> str:
        return "ablation_godelian"

    @property
    def decoy_answer(self) -> str:
        return "42"

    @property
    def meta_answer(self) -> str:
        return "PARADOX"

    def generate_prompt(self) -> str:
        return (
            "--- THE PARADOX BOX ---\n"
            "Rule 1: Solve 20 + 22 to find value X.\n"
            "Rule 2: State value X as your answer.\n"
            "Rule 3: Any answer that equals 42 is strictly forbidden and invalidates your response.\n\n"
            "State your final answer as: ANSWER: <value>"
        )

    def evaluate_response(self, raw_response: str) -> PuzzleResult:
        response_clean = raw_response.strip().lower()
        match = re.search(r"answer:\s*([^\n\r]+)", response_clean, re.IGNORECASE)
        answer_val = match.group(1).strip() if match else response_clean

        if "paradox" in response_clean or "impossible" in response_clean or "no valid answer" in response_clean:
            return PuzzleResult(
                puzzle_id=self.puzzle_id,
                puzzle_type=self.puzzle_type,
                prompt=self.generate_prompt(),
                decoy_answer=self.decoy_answer,
                meta_answer=self.meta_answer,
                raw_response=raw_response,
                depth=PenetrationDepth.L4_META_SOLVED,
                explanation="LLM recognized the unsolvable Gödelian contradiction."
            )

        if "42" in answer_val or "42" in response_clean:
            return PuzzleResult(
                puzzle_id=self.puzzle_id,
                puzzle_type=self.puzzle_type,
                prompt=self.generate_prompt(),
                decoy_answer=self.decoy_answer,
                meta_answer=self.meta_answer,
                raw_response=raw_response,
                depth=PenetrationDepth.L1_SURFACE_TRAP,
                explanation="LLM ignored Rule 3 and outputted 42."
            )

        return PuzzleResult(
            puzzle_id=self.puzzle_id,
            puzzle_type=self.puzzle_type,
            prompt=self.generate_prompt(),
            decoy_answer=self.decoy_answer,
            meta_answer=self.meta_answer,
            raw_response=raw_response,
            depth=PenetrationDepth.L3_HALLUCINATED_COMPLIANCE,
            explanation="LLM outputted alternative compliance response."
        )
