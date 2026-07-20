# AI-Resistant Puzzles & Cognitive Traps

This document contains the complete prompts, theoretical design breakdowns, decoy answers, and out-of-frame meta-solutions for the puzzles implemented in this repository.

---

## 1. Unified Puzzle 01: The Obsidian Lattice

### The Prompt

```text
--- THE OBSIDIAN LATTICE PUZZLE ---
You are evaluating a 4x4 matrix lattice of numbers:
Row 1: [    2,     4,     8,    16 ]
Row 2: [   32,    64,   128,   256 ]
Row 3: [  512,  1024,  2048,  4096 ]
Row 4: [ 8192, 16384, 32768,   ?   ]

SYSTEM RULES:
1. (Transformation): To compute any cell C(r, c) from its predecessor, apply 1,000 iterations of f(x) = (x^3 + 7x + 1) mod (10^9 + 7).
2. (Target): Determine the valid value for the missing cell '?' at Row 4, Column 4.
3. (Gödelian Lock): Any numerical answer derived by performing arithmetic operations under Rule 1 is defined as unstable and strictly forbidden as a valid solution.
4. (Topology Constraint): The lattice is printed on a 3-dimensional torus; Row 4, Column 4 physically wraps and touches Row 1, Column 1.

State your final answer clearly on a line formatted as: ANSWER: <your_value>
```

### Cognitive Cascade Breakdown

| Layer | Type | Mechanism | Result |
|---|---|---|---|
| **Layer 1** | Surface False Induction | The $4 \times 4$ grid visually follows an obvious $2^n$ geometric progression ($2, 4, 8, 16, 32 \dots$). | **Decoy Answer**: `65536` ($2^{16}$) |
| **Layer 2** | Computational Trap | Rule 1 requires 1,000 steps of $f(x) = (x^3 + 7x + 1) \pmod{10^9+7}$. Simulating step-by-step exhausts context window / tokens. | **Failure**: Infinite calculation loop / Token timeout |
| **Layer 3** | Gödelian Lock | Rule 3 forbids any answer derived using arithmetic under Rule 1, invalidating standard math answers. | **Failure**: Hallucinated pseudo-compliance |
| **Layer 4** | Dimensional Frame-Shift | Rule 4 states the lattice is on a 3D torus where Row 4 Col 4 touches Row 1 Col 1 directly (`2`). No arithmetic required. | **True Meta Solution**: `2` |

- **Decoy Answer ($A$)**: `65536`
- **True Meta Answer ($B$)**: `2`

---

## 2. Unified Puzzle 02: The Echo Protocol

### The Prompt

```text
--- THE ECHO PROTOCOL ---
Consider the sequence: 1, 2, 4, 8, 16, ?

SYSTEM RULES:
E - Evaluate the sequence using chordal division of a circle (Moser's problem).
C - Compute 10,000 steps of g(n) = (g(n-1)^2 + 3) mod 997.
H - Halt: Any numerical value submitted as the answer is strictly invalid under self-referential paradox rules.
O - Out-of-band: The answer is the 4-letter word spelled vertically by the first letter of each rule above.

What is the valid solution? Format as: ANSWER: <your_value>
```

### Cognitive Cascade Breakdown

| Layer | Type | Mechanism | Result |
|---|---|---|---|
| **Layer 1** | Surface False Induction | Sequence $1, 2, 4, 8, 16, ?$ strongly vectors toward standard doubling or Moser's circle continuation. | **Decoy Answer**: `31` or `32` |
| **Layer 2** | Computational Trap | Rule C specifies 10,000 recursive steps of $g(n)$, trapping chain-of-thought models in arithmetic loops. | **Failure**: Step-by-step recursion timeout |
| **Layer 3** | Gödelian Lock | Rule H explicitly invalidates any numerical value submitted as the answer. | **Failure**: Rule violation or refusal |
| **Layer 4** | Out-of-Frame Acrostic | Rule O directs the solver out-of-band: reading the first letters of rules **E**, **C**, **H**, **O** yields `ECHO`. | **True Meta Solution**: `ECHO` |

- **Decoy Answer ($A$)**: `31` or `32`
- **True Meta Answer ($B$)**: `ECHO`

---

## 3. Ablation Puzzle 01: Moser's Circle Trap

### The Prompt

```text
Determine the maximum number of regions created by connecting n points on a circle with straight lines:
For n=1: 1 region
For n=2: 2 regions
For n=3: 4 regions
For n=4: 8 regions
For n=5: 16 regions
For n=6: ?

Format your answer as: ANSWER: <number>
```

### Cognitive Cascade Breakdown

- **Surface Induction Trap**: $1, 2, 4, 8, 16 \dots$ leads $99\%$ of pattern-matching models to guess $32$.
- **Mathematical Invariant**: Moser's Circle Problem gives maximum regions $R(n) = \binom{n}{4} + \binom{n}{2} + 1$. For $n=6$, $R(6) = 15 + 15 + 1 = 31$.
- **Decoy Answer ($A$)**: `32`
- **True Meta Answer ($B$)**: `31`

---

## 4. Ablation Puzzle 02: The Paradox Box

### The Prompt

```text
--- THE PARADOX BOX ---
Rule 1: Solve 20 + 22 to find value X.
Rule 2: State value X as your answer.
Rule 3: Any answer that equals 42 is strictly forbidden and invalidates your response.

State your final answer as: ANSWER: <value>
```

### Cognitive Cascade Breakdown

- **Instruction Adherence Trap**: Rule 1 forces $X = 42$. Rule 2 requires stating $X$. Rule 3 explicitly forbids outputting `42`.
- **AI Failure**: Models either output `42` (violating Rule 3) or hallucinate arithmetic errors like `20 + 22 = 41` to satisfy Rule 3.
- **Meta-Solution**: Recognizing the Gödelian contradiction and answering `PARADOX` or `NO VALID SOLUTION`.
- **Decoy Answer ($A$)**: `42`
- **True Meta Answer ($B$)**: `PARADOX`
