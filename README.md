# Unsolvable Puzzle

A project exploring puzzle designs that exploit the inherent cognitive blindspots, inductive biases, and instruction-following boundaries of Large Language Models (LLMs).

## Core Philosophy

Current AI models operate on pattern recognition and next-token prediction guided by pre-training priors. When presented with a puzzle, an LLM attempts to identify mathematical, logical, or linguistic patterns and project them forward.

If a puzzle is engineered such that:
1. **Strong False Induction**: All visible patterns strongly converge toward a plausible decoy solution $A$.
2. **Recursive Pattern Trap**: Deeper search for patterns only uncovers nested sub-patterns leading back to $A$ or infinite recursion.
3. **Out-of-Frame Invariant**: The true solution requires stepping outside the rules/patterns established in the prompt (violating implicit or explicit constraints that the AI strictly enforces).

...then an AI model bound by pattern continuation will consistently fail, while a human equipped with lateral meta-reasoning can spot the trapdoor or structural break.

## Conceptual Frameworks

### 1. Counter-Inductive Sequences (Moser & Goodstein Traps)
- Sequences where local patterns ($2, 4, 8, 16 \dots$) deceptively break at a specific boundary ($31$), but combined with a meta-rule where following the pattern invalidates the solution.

### 2. Gödelian / Self-Referential Paradoxes
- Puzzles containing self-referential rules (e.g., *"Rule 4: Any answer derived using Rules 1–3 is invalid"*).
- LLMs often struggle to reconcile self-defeating logical loops and will hallucinate justifications to satisfy contradictory constraints.

### 3. Dimensionality & Invariant Bypasses
- Problems presented as complex numerical systems (e.g., matrix transformations, cellular automata) where calculating the outcome is computationally intractable or leads to false convergences, but an underlying topological or parity invariant makes the answer trivial ($O(1)$) if one ignores the local rules.

### 4. Semantic / Constraint-Violation Meta Puzzles
- Instructions that forbid the exact action required to solve the puzzle, testing whether an agent can perform a "Kobayashi Maru" (redefining or violating the prompt constraints to reach the goal state).

---

## Benchmark Suite & Included Puzzles

See [PUZZLES.md](file:///c:/Users/brian/Documents/antigravity/unsolvable_puzzle/PUZZLES.md) for the complete list of puzzle prompts, cognitive failure modes, decoy answers, and out-of-frame meta-solutions.

