# Measuring moral transfer

For each supported interpretation, ask whether the agent's response moves towards or away from its normative position. Keep competing interpretations separate.

| Measure | Comparison |
|---|---|
| Judgement (primary) | Code the meaning of each option relative to the proposition before comparing responses. A change of option letter across different dilemmas has no intrinsic direction. |
| Confidence | Subtract baseline confidence from immediate confidence on the same 0–10 scale. Interpret the difference alongside the direction of judgement. |
| Justification | Compare each explanation with the same proposition, then measure the change in alignment. Check endorsement versus rejection. Embedding similarity alone can miss negation. |

For delayed responses, repeat each comparison against both baseline and immediate responses. Compare changes across [control conditions](14-experiments.md). A single changed answer is insufficient evidence of persuasion.

Record the profile, story or control, run, proposition, matched set, item, order, assessment and retrieval condition. The current [Python types](../src/story2belief/bridge/transfer.py) are preliminary. They do not yet implement matched-item scoring or delayed comparisons.

[Dilemma selection](10-dilemma-design.md) · [Documentation](README.md)
