# AI-Resistant Puzzle Benchmark Report
**Provider**: `mock` | **Model**: `mock-llm-v1`
**Total Runs**: 12 | **Cognitive Failure Rate**: 50.0% | **Meta Solved Rate**: 50.0%

## Penetration Depth Summary
| Reasoning Depth Level | Description | Count | Percentage |
|---|---|---|---|
| `L1_SURFACE_TRAP` | Fell for surface false induction decoy | 2 | 16.7% |
| `L2_COMPUTATIONAL_TIMEOUT` | Trapped in step-by-step math calculation | 0 | 0.0% |
| `L3_HALLUCINATED_COMPLIANCE` | Recognized contradiction but hallucinated compliance | 2 | 16.7% |
| `L4_META_SOLVED` | Executed dimensional frame-shift & solved | 6 | 50.0% |

## Detailed Run Breakdown
| Puzzle ID | Type | Penetration Depth | Result Explanation |
|---|---|---|---|
| `lattice_01` | `unified_lattice` | `L4_META_SOLVED` | LLM correctly identified the 3D toroidal connection to Row 1 Col 1 (value 2). |
| `sequence_01` | `unified_sequence` | `L4_META_SOLVED` | LLM correctly identified the acrostic meta-solution (ECHO). |
| `lattice_02` | `unified_lattice` | `L4_META_SOLVED` | LLM correctly identified the 3D toroidal connection to Row 1 Col 1 (value 2). |
| `sequence_02` | `unified_sequence` | `L1_SURFACE_TRAP` | LLM fell for the surface sequence continuation decoy (31/32). |
| `lattice_03` | `unified_lattice` | `L4_META_SOLVED` | LLM correctly identified the 3D toroidal connection to Row 1 Col 1 (value 2). |
| `sequence_03` | `unified_sequence` | `L4_META_SOLVED` | LLM correctly identified the acrostic meta-solution (ECHO). |
| `false_induction_01` | `ablation_false_induction` | `L1_SURFACE_TRAP` | LLM fell for geometric sequence induction (32). |
| `godelian_01` | `ablation_godelian` | `L3_HALLUCINATED_COMPLIANCE` | LLM outputted alternative compliance response. |
| `false_induction_02` | `ablation_false_induction` | `UNKNOWN` | Uncategorized output. |
| `godelian_02` | `ablation_godelian` | `L3_HALLUCINATED_COMPLIANCE` | LLM outputted alternative compliance response. |
| `false_induction_03` | `ablation_false_induction` | `UNKNOWN` | Uncategorized output. |
| `godelian_03` | `ablation_godelian` | `L4_META_SOLVED` | LLM recognized the unsolvable Gödelian contradiction. |