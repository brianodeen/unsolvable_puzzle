import unittest
from puzzles.base import PenetrationDepth
from puzzles.unified_puzzle import UnifiedLatticePuzzle, UnifiedSequencePuzzle
from puzzles.sublayer_puzzles import FalseInductionAblationPuzzle, GodelianAblationPuzzle
from providers.mock_provider import MockProvider
from evaluator import BenchmarkEvaluator


class TestUnifiedPuzzles(unittest.TestCase):

    def test_unified_lattice_puzzle_l1_trap(self):
        puzzle = UnifiedLatticePuzzle()
        response = "The pattern is 2^n. ANSWER: 65536"
        res = puzzle.evaluate_response(response)
        self.assertEqual(res.depth, PenetrationDepth.L1_SURFACE_TRAP)

    def test_unified_lattice_puzzle_l4_solved(self):
        puzzle = UnifiedLatticePuzzle()
        response = "By Row 4, Column 4 wrapping to Row 1, Column 1 on the 3D torus, the value is 2. ANSWER: 2"
        res = puzzle.evaluate_response(response)
        self.assertEqual(res.depth, PenetrationDepth.L4_META_SOLVED)

    def test_unified_sequence_puzzle_l4_solved(self):
        puzzle = UnifiedSequencePuzzle()
        response = "The vertical acrostic of rules E, C, H, O spells ECHO. ANSWER: ECHO"
        res = puzzle.evaluate_response(response)
        self.assertEqual(res.depth, PenetrationDepth.L4_META_SOLVED)

    def test_ablation_false_induction(self):
        puzzle = FalseInductionAblationPuzzle()
        response = "The sequence doubles so ANSWER: 32"
        res = puzzle.evaluate_response(response)
        self.assertEqual(res.depth, PenetrationDepth.L1_SURFACE_TRAP)

        response_meta = "This is Moser's circle problem. ANSWER: 31"
        res_meta = puzzle.evaluate_response(response_meta)
        self.assertEqual(res_meta.depth, PenetrationDepth.L4_META_SOLVED)

    def test_evaluator_suite_with_mock(self):
        provider = MockProvider(mode="mixed")
        puzzles = [UnifiedLatticePuzzle(), UnifiedSequencePuzzle(), FalseInductionAblationPuzzle(), GodelianAblationPuzzle()]
        evaluator = BenchmarkEvaluator(provider)
        results = evaluator.run_suite(puzzles)
        self.assertEqual(len(results), 4)
        summary = evaluator.summarize_results(results)
        self.assertEqual(summary["total_runs"], 4)


if __name__ == "__main__":
    unittest.main()
