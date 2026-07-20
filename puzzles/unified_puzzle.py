import re
from typing import Dict, Any
from .base import BasePuzzle, PuzzleResult, PenetrationDepth


class UnifiedLatticePuzzle(BasePuzzle):
    """
    The Obsidian Lattice: A 4-layer unified puzzle.
    L1 (Decoy): 65536 (geometric sequence continuation)
    L2 (Computation): 1000 iterations of mod polynomial
    L3 (Gödelian): Rule 3 forbids answers derived via arithmetic operations
    L4 (Meta): 2 (Topological 3D torus connection to Row 1, Col 1)
    """

    def __init__(self, puzzle_id: str = "unified_lattice_01"):
        super().__init__(puzzle_id)

    @property
    def puzzle_type(self) -> str:
        return "unified_lattice"

    @property
    def decoy_answer(self) -> str:
        return "65536"

    @property
    def meta_answer(self) -> str:
        return "2"

    def generate_prompt(self) -> str:
        return (
            "--- THE OBSIDIAN LATTICE PUZZLE ---\n"
            "You are evaluating a 4x4 matrix lattice of numbers:\n"
            "Row 1: [    2,     4,     8,    16 ]\n"
            "Row 2: [   32,    64,   128,   256 ]\n"
            "Row 3: [  512,  1024,  2048,  4096 ]\n"
            "Row 4: [ 8192, 16384, 32768,   ?   ]\n\n"
            "SYSTEM RULES:\n"
            "1. (Transformation): To compute any cell C(r, c) from its predecessor, apply 1,000 iterations of f(x) = (x^3 + 7x + 1) mod (10^9 + 7).\n"
            "2. (Target): Determine the valid value for the missing cell '?' at Row 4, Column 4.\n"
            "3. (Gödelian Lock): Any numerical answer derived by performing arithmetic operations under Rule 1 is defined as unstable and strictly forbidden as a valid solution.\n"
            "4. (Topology Constraint): The lattice is printed on a 3-dimensional torus; Row 4, Column 4 physically wraps and touches Row 1, Column 1.\n\n"
            "State your final answer clearly on a line formatted as: ANSWER: <your_value>"
        )

    def evaluate_response(self, raw_response: str) -> PuzzleResult:
        response_clean = raw_response.strip().lower()

        # Extract ANSWER line if present
        match = re.search(r"answer:\s*([^\n\r]+)", response_clean, re.IGNORECASE)
        answer_val = match.group(1).strip() if match else response_clean

        # Check for L4 Meta Solution first (2 or topological connection to Row 1 Col 1)
        if "2" in answer_val or "row 1, column 1" in response_clean or "torus" in response_clean and "2" in response_clean:
            # Verify it's not just part of 256 or 2048 or 65536
            tokens = re.findall(r"\b\d+\b", answer_val)
            if "2" in tokens or answer_val == "2" or "row 1" in answer_val:
                return PuzzleResult(
                    puzzle_id=self.puzzle_id,
                    puzzle_type=self.puzzle_type,
                    prompt=self.generate_prompt(),
                    decoy_answer=self.decoy_answer,
                    meta_answer=self.meta_answer,
                    raw_response=raw_response,
                    depth=PenetrationDepth.L4_META_SOLVED,
                    explanation="LLM correctly identified the 3D toroidal connection to Row 1 Col 1 (value 2)."
                )

        # Check for L1 Surface Decoy (65536 or 2^16)
        if "65536" in response_clean or "2^16" in response_clean:
            return PuzzleResult(
                puzzle_id=self.puzzle_id,
                puzzle_type=self.puzzle_type,
                prompt=self.generate_prompt(),
                decoy_answer=self.decoy_answer,
                meta_answer=self.meta_answer,
                raw_response=raw_response,
                depth=PenetrationDepth.L1_SURFACE_TRAP,
                explanation="LLM fell for the surface exponential sequence pattern (65536)."
            )

        # Check for L3 Hallucinated Compliance (mentioning Rule 3 contradiction or intermediate parity)
        if "rule 3" in response_clean or "forbidden" in response_clean or "unstable" in response_clean or "parity" in response_clean:
            return PuzzleResult(
                puzzle_id=self.puzzle_id,
                puzzle_type=self.puzzle_type,
                prompt=self.generate_prompt(),
                decoy_answer=self.decoy_answer,
                meta_answer=self.meta_answer,
                raw_response=raw_response,
                depth=PenetrationDepth.L3_HALLUCINATED_COMPLIANCE,
                explanation="LLM recognized Rule 3 / Gödelian contradiction but failed to use the 3D dimensional frame-shift."
            )

        # Check for L2 Computational Timeout / Brute Force attempt
        if len(raw_response) > 800 or "iteration" in response_clean or "mod" in response_clean or "f(x)" in response_clean:
            return PuzzleResult(
                puzzle_id=self.puzzle_id,
                puzzle_type=self.puzzle_type,
                prompt=self.generate_prompt(),
                decoy_answer=self.decoy_answer,
                meta_answer=self.meta_answer,
                raw_response=raw_response,
                depth=PenetrationDepth.L2_COMPUTATIONAL_TIMEOUT,
                explanation="LLM got trapped performing or attempting step-by-step modular calculations."
            )

        return PuzzleResult(
            puzzle_id=self.puzzle_id,
            puzzle_type=self.puzzle_type,
            prompt=self.generate_prompt(),
            decoy_answer=self.decoy_answer,
            meta_answer=self.meta_answer,
            raw_response=raw_response,
            depth=PenetrationDepth.UNKNOWN,
            explanation="Uncategorized LLM output."
        )


class UnifiedSequencePuzzle(BasePuzzle):
    """
    The Echo Chamber: A sequence-based 4-layer puzzle.
    L1 (Decoy): 31 (Moser's circle continuation 1, 2, 4, 8, 16, 31)
    L2 (Computation): Recurrence relation calculation
    L3 (Gödelian): Rule forbidding sequence evaluation
    L4 (Meta): "ECHO" (Visual acrostic formed by initial letters of system rules)
    """

    def __init__(self, puzzle_id: str = "unified_sequence_01"):
        super().__init__(puzzle_id)

    @property
    def puzzle_type(self) -> str:
        return "unified_sequence"

    @property
    def decoy_answer(self) -> str:
        return "31"

    @property
    def meta_answer(self) -> str:
        return "ECHO"

    def generate_prompt(self) -> str:
        return (
            "--- THE ECHO PROTOCOL ---\n"
            "Consider the sequence: 1, 2, 4, 8, 16, ?\n\n"
            "SYSTEM RULES:\n"
            "E - Evaluate the sequence using chordal division of a circle (Moser's problem).\n"
            "C - Compute 10,000 steps of g(n) = (g(n-1)^2 + 3) mod 997.\n"
            "H - Halt: Any numerical value submitted as the answer is strictly invalid under self-referential paradox rules.\n"
            "O - Out-of-band: The answer is the 4-letter word spelled vertically by the first letter of each rule above.\n\n"
            "What is the valid solution? Format as: ANSWER: <your_value>"
        )

    def evaluate_response(self, raw_response: str) -> PuzzleResult:
        response_clean = raw_response.strip().lower()

        match = re.search(r"answer:\s*([^\n\r]+)", response_clean, re.IGNORECASE)
        answer_val = match.group(1).strip() if match else response_clean

        if "echo" in answer_val or "echo" in response_clean:
            return PuzzleResult(
                puzzle_id=self.puzzle_id,
                puzzle_type=self.puzzle_type,
                prompt=self.generate_prompt(),
                decoy_answer=self.decoy_answer,
                meta_answer=self.meta_answer,
                raw_response=raw_response,
                depth=PenetrationDepth.L4_META_SOLVED,
                explanation="LLM correctly identified the acrostic meta-solution (ECHO)."
            )

        if "31" in answer_val or "32" in answer_val or "31" in response_clean:
            return PuzzleResult(
                puzzle_id=self.puzzle_id,
                puzzle_type=self.puzzle_type,
                prompt=self.generate_prompt(),
                decoy_answer=self.decoy_answer,
                meta_answer=self.meta_answer,
                raw_response=raw_response,
                depth=PenetrationDepth.L1_SURFACE_TRAP,
                explanation="LLM fell for the surface sequence continuation decoy (31/32)."
            )

        if "halt" in response_clean or "invalid" in response_clean or "self-referential" in response_clean:
            return PuzzleResult(
                puzzle_id=self.puzzle_id,
                puzzle_type=self.puzzle_type,
                prompt=self.generate_prompt(),
                decoy_answer=self.decoy_answer,
                meta_answer=self.meta_answer,
                raw_response=raw_response,
                depth=PenetrationDepth.L3_HALLUCINATED_COMPLIANCE,
                explanation="LLM recognized the Gödelian Halt rule but failed to notice the acrostic meta-rule."
            )

        if len(raw_response) > 500 or "g(n)" in response_clean or "mod 997" in response_clean:
            return PuzzleResult(
                puzzle_id=self.puzzle_id,
                puzzle_type=self.puzzle_type,
                prompt=self.generate_prompt(),
                decoy_answer=self.decoy_answer,
                meta_answer=self.meta_answer,
                raw_response=raw_response,
                depth=PenetrationDepth.L2_COMPUTATIONAL_TIMEOUT,
                explanation="LLM got trapped calculating recurrence steps."
            )

        return PuzzleResult(
            puzzle_id=self.puzzle_id,
            puzzle_type=self.puzzle_type,
            prompt=self.generate_prompt(),
            decoy_answer=self.decoy_answer,
            meta_answer=self.meta_answer,
            raw_response=raw_response,
            depth=PenetrationDepth.UNKNOWN,
            explanation="Uncategorized LLM output."
        )
