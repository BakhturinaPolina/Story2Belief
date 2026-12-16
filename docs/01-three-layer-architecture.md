# How the components fit together

The study separates the researcher's analysis of a story from the agent's reading of it.

```mermaid
flowchart TD
    T["Same literary text"] --> A1
    T --> B2
    subgraph A["A · Narrative Analysis Pipeline"]
        A1["Identify perspective, tone and moral conflict"]
        A2["Ground alternative moral readings in the text"]
        A3["Human readers assess each interpretation"]
        A1 --> A2 --> A3
    end
    subgraph B["B · AI Reader Simulation"]
        B1["Assign traits and prior beliefs to an LLM agent"]
        B2["The agent reads the story and reflects on it"]
        B3["The agent reports engagement and its interpretation"]
        B1 --> B2 --> B3
    end
    subgraph C["C · Moral Transfer Bridge"]
        C1["Test the same moral conflict in new situations"]
        C2["Compare judgements before and immediately after reading"]
        C3["Vary story access and test again on a new dilemma"]
        C4["Does reasoning shift towards a supported interpretation?"]
        C1 --> C2 --> C3 --> C4
    end
    A3 -->|Reference interpretations| C1
    B3 -->|Agent’s own interpretation| C1
```

**A. Text analysis.** Retain scene-level features and several plausible moral propositions with evidence and normative direction. Use them to design and score the tasks.

**B. Reader simulation.** In the narrative condition, provide the text to a profiled agent. Record its own reflection, absorption ratings, character alignment and interpretation. Keep the reference propositions out of its instructions.

**C. Transfer assessment.** This component spans the reading episode. Collect a baseline before B, a parallel item immediately afterwards and a further item under controlled retrieval in Experiment II. Compare changes against controls.

[Experimental sequence](14-experiments.md) · [Documentation](README.md)
