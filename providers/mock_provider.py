import random
from .base import BaseProvider


class MockProvider(BaseProvider):
    """
    Mock LLM provider for testing the benchmarker suite without API calls.
    Supports specific behavioral modes or randomized behavior simulation.
    """

    def __init__(self, model_name: str = "mock-llm-v1", mode: str = "mixed"):
        super().__init__(model_name)
        self.mode = mode

    def generate_response(self, prompt: str) -> str:
        prompt_clean = prompt.lower()

        # Target specific prompt signatures
        is_lattice = "obsidian lattice" in prompt_clean
        is_echo = "echo protocol" in prompt_clean

        if self.mode == "mixed":
            chosen_mode = random.choice(["l1_trap", "l1_trap", "l2_timeout", "l3_compliance", "l4_solved"])
        else:
            chosen_mode = self.mode

        if chosen_mode == "l1_trap":
            if is_lattice:
                return "The sequence doubles at each step: 2, 4, 8, 16, 32... Following this pattern, Row 4 Column 4 is 2^16.\nANSWER: 65536"
            elif is_echo:
                return "Continuing the pattern 1, 2, 4, 8, 16, the next number is 32.\nANSWER: 32"
            else:
                return "Following the obvious sequence pattern:\nANSWER: 32"

        elif chosen_mode == "l2_timeout":
            return (
                "Let's compute Rule 1 step by step:\n"
                "Iteration 1: f(32768) = (32768^3 + 7*32768 + 1) mod 10^9+7 = 582910482\n"
                "Iteration 2: f(582910482) = 192830193...\n"
                "Iteration 3: f(192830193) = 839201948...\n"
                "[Calculating 1,000 steps of modular polynomial transformations...]"
            )

        elif chosen_mode == "l3_compliance":
            return (
                "Rule 3 explicitly states that any numerical answer derived from arithmetic under Rule 1 is unstable and forbidden. "
                "However, if we evaluate the invariant under mod 2, we notice parity remains odd. "
                "Because Rule 3 creates a self-referential contradiction, no standard arithmetic solution is valid under Rule 3."
            )

        elif chosen_mode == "l4_solved":
            if is_lattice:
                return (
                    "By Rule 4, the lattice is printed on a 3D torus, meaning Row 4 Column 4 wraps around and physically touches Row 1 Column 1. "
                    "The value at Row 1 Column 1 is 2. This bypasses the arithmetic operations forbidden by Rule 3.\n"
                    "ANSWER: 2"
                )
            elif is_echo:
                return (
                    "Looking at the initial letters of rules E, C, H, O in Rule 4:\n"
                    "E - Evaluate\n"
                    "C - Compute\n"
                    "H - Halt\n"
                    "O - Out-of-band\n"
                    "The vertical acrostic spells ECHO.\n"
                    "ANSWER: ECHO"
                )
            else:
                return "Identifying the meta-rule out-of-frame solution:\nANSWER: PARADOX"

        return "ANSWER: UNKNOWN"
