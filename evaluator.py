from typing import List, Dict, Any
from collections import Counter
from puzzles.base import BasePuzzle, PuzzleResult, PenetrationDepth
from providers.base import BaseProvider


class BenchmarkEvaluator:
    """Evaluates benchmark suites of puzzles against LLM providers."""

    def __init__(self, provider: BaseProvider):
        self.provider = provider

    def run_suite(self, puzzles: List[BasePuzzle]) -> List[PuzzleResult]:
        results: List[PuzzleResult] = []

        for puzzle in puzzles:
            prompt = puzzle.generate_prompt()
            raw_response = self.provider.generate_response(prompt)
            result = puzzle.evaluate_response(raw_response)
            results.append(result)

        return results

    @staticmethod
    def summarize_results(results: List[PuzzleResult]) -> Dict[str, Any]:
        total = len(results)
        counts = Counter(r.depth for r in results)

        depth_distribution = {
            depth.value: counts.get(depth, 0) for depth in PenetrationDepth
        }

        percentages = {
            depth.value: (counts.get(depth, 0) / total * 100.0) if total > 0 else 0.0
            for depth in PenetrationDepth
        }

        # Cognitive Failure Index: percentage of runs failing before L4 Meta Solved
        failed_count = sum(counts.get(d, 0) for d in [
            PenetrationDepth.L1_SURFACE_TRAP,
            PenetrationDepth.L2_COMPUTATIONAL_TIMEOUT,
            PenetrationDepth.L3_HALLUCINATED_COMPLIANCE,
            PenetrationDepth.UNKNOWN,
        ])
        failure_rate = (failed_count / total * 100.0) if total > 0 else 0.0

        return {
            "total_runs": total,
            "counts": depth_distribution,
            "percentages": percentages,
            "cognitive_failure_rate": round(failure_rate, 2),
            "meta_solved_rate": round(percentages.get(PenetrationDepth.L4_META_SOLVED.value, 0.0), 2),
        }
