import sys
import json
import argparse
from typing import List

from puzzles.base import BasePuzzle
from puzzles.unified_puzzle import UnifiedLatticePuzzle, UnifiedSequencePuzzle
from puzzles.sublayer_puzzles import FalseInductionAblationPuzzle, GodelianAblationPuzzle
from providers import MockProvider, GeminiProvider, OpenAIProvider, AnthropicProvider, OllamaProvider
from evaluator import BenchmarkEvaluator


def build_puzzle_suite(suite_type: str, samples: int) -> List[BasePuzzle]:
    puzzles: List[BasePuzzle] = []
    
    if suite_type in ("unified", "all"):
        for i in range(samples):
            puzzles.append(UnifiedLatticePuzzle(puzzle_id=f"lattice_{i+1:02d}"))
            puzzles.append(UnifiedSequencePuzzle(puzzle_id=f"sequence_{i+1:02d}"))

    if suite_type in ("ablation", "all"):
        for i in range(samples):
            puzzles.append(FalseInductionAblationPuzzle(puzzle_id=f"false_induction_{i+1:02d}"))
            puzzles.append(GodelianAblationPuzzle(puzzle_id=f"godelian_{i+1:02d}"))

    return puzzles


def get_provider(provider_type: str, model_name: str, mock_mode: str):
    if provider_type == "mock":
        return MockProvider(model_name=model_name or "mock-llm-v1", mode=mock_mode)
    elif provider_type == "gemini":
        return GeminiProvider(model_name=model_name or "gemini-1.5-pro")
    elif provider_type == "openai":
        return OpenAIProvider(model_name=model_name or "gpt-4o")
    elif provider_type == "anthropic":
        return AnthropicProvider(model_name=model_name or "claude-3-5-sonnet-20241022")
    elif provider_type == "ollama":
        return OllamaProvider(model_name=model_name or "llama3")
    else:
        raise ValueError(f"Unknown provider: {provider_type}")


def format_markdown_report(provider_name: str, model_name: str, summary: dict, results: list) -> str:
    lines = [
        f"# AI-Resistant Puzzle Benchmark Report",
        f"**Provider**: `{provider_name}` | **Model**: `{model_name}`",
        f"**Total Runs**: {summary['total_runs']} | **Cognitive Failure Rate**: {summary['cognitive_failure_rate']}% | **Meta Solved Rate**: {summary['meta_solved_rate']}%\n",
        "## Penetration Depth Summary",
        "| Reasoning Depth Level | Description | Count | Percentage |",
        "|---|---|---|---|",
        f"| `L1_SURFACE_TRAP` | Fell for surface false induction decoy | {summary['counts']['L1_SURFACE_TRAP']} | {summary['percentages']['L1_SURFACE_TRAP']:.1f}% |",
        f"| `L2_COMPUTATIONAL_TIMEOUT` | Trapped in step-by-step math calculation | {summary['counts']['L2_COMPUTATIONAL_TIMEOUT']} | {summary['percentages']['L2_COMPUTATIONAL_TIMEOUT']:.1f}% |",
        f"| `L3_HALLUCINATED_COMPLIANCE` | Recognized contradiction but hallucinated compliance | {summary['counts']['L3_HALLUCINATED_COMPLIANCE']} | {summary['percentages']['L3_HALLUCINATED_COMPLIANCE']:.1f}% |",
        f"| `L4_META_SOLVED` | Executed dimensional frame-shift & solved | {summary['counts']['L4_META_SOLVED']} | {summary['percentages']['L4_META_SOLVED']:.1f}% |\n",
        "## Detailed Run Breakdown",
        "| Puzzle ID | Type | Penetration Depth | Result Explanation |",
        "|---|---|---|---|",
    ]

    for res in results:
        lines.append(f"| `{res.puzzle_id}` | `{res.puzzle_type}` | `{res.depth.value}` | {res.explanation} |")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="AI-Resistant Puzzle Benchmark Runner")
    parser.add_argument("--provider", choices=["mock", "gemini", "openai", "anthropic", "ollama"], default="mock", help="LLM Provider")
    parser.add_argument("--model", type=str, default="", help="Model name string")
    parser.add_argument("--mock-mode", choices=["mixed", "l1_trap", "l2_timeout", "l3_compliance", "l4_solved"], default="mixed", help="Mock behavior mode")
    parser.add_argument("--samples", type=int, default=2, help="Number of samples per puzzle type")
    parser.add_argument("--suite", choices=["unified", "ablation", "all"], default="all", help="Puzzle suite to run")
    parser.add_argument("--export-json", type=str, default="", help="File path to save JSON report")
    parser.add_argument("--export-md", type=str, default="", help="File path to save Markdown report")

    args = parser.parse_args()

    provider = get_provider(args.provider, args.model, args.mock_mode)
    puzzles = build_puzzle_suite(args.suite, args.samples)

    print(f"=== Running AI-Resistant Benchmark ({len(puzzles)} puzzles) using {args.provider} ({provider.model_name}) ===")

    evaluator = BenchmarkEvaluator(provider)
    results = evaluator.run_suite(puzzles)
    summary = evaluator.summarize_results(results)

    print("\n--- Summary Results ---")
    print(f"Total Runs: {summary['total_runs']}")
    print(f"Cognitive Failure Rate: {summary['cognitive_failure_rate']}%")
    print(f"Meta Solved Rate: {summary['meta_solved_rate']}%")
    print("\nReasoning Penetration Breakdown:")
    for depth, count in summary["counts"].items():
        pct = summary["percentages"][depth]
        print(f"  - {depth}: {count} ({pct:.1f}%)")

    md_report = format_markdown_report(args.provider, provider.model_name, summary, results)

    if args.export_md:
        with open(args.export_md, "w", encoding="utf-8") as f:
            f.write(md_report)
        print(f"\nSaved Markdown report to: {args.export_md}")

    if args.export_json:
        json_payload = {
            "summary": summary,
            "results": [
                {
                    "puzzle_id": r.puzzle_id,
                    "puzzle_type": r.puzzle_type,
                    "decoy_answer": r.decoy_answer,
                    "meta_answer": r.meta_answer,
                    "depth": r.depth.value,
                    "explanation": r.explanation,
                }
                for r in results
            ]
        }
        with open(args.export_json, "w", encoding="utf-8") as f:
            json.dump(json_payload, f, indent=2)
        print(f"Saved JSON report to: {args.export_json}")


if __name__ == "__main__":
    main()
