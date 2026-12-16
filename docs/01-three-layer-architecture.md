# How the components fit together

The study separates the researcher's analysis of a story from the agent's reading of it.

```mermaid
flowchart TD
    T["Story"] --> A["A · Analyse text and propose interpretations"]
    A --> H["Human review of evidence and dilemma matches"]
    H --> D["Parallel dilemma sets"]
    T --> B["B · Simulate reading"]
    P["Reader profile and prior beliefs"] --> B
    D --> C["C · Compare responses across assessments"]
    B --> C
```

**A. Text analysis.** Retain scene-level features and several plausible moral propositions with evidence and normative direction. Use them to design and score the tasks.

**B. Reader simulation.** In the narrative condition, provide the text to a profiled agent. Record its own reflection, absorption ratings, character alignment and interpretation. Keep the reference propositions out of its instructions.

**C. Transfer assessment.** This component spans the reading episode. Collect a baseline before B, a parallel item immediately afterwards and a further item under controlled retrieval in Experiment II. Compare changes against controls.

[Experimental sequence](14-experiments.md) · [Documentation](README.md)
