# Story2Belief

### Modeling the Moral Impact of Literature with LLM-Based Agent Modeling

*Polina Bakhturina · Doctoral research in progress · Johannes Gutenberg University Mainz*

**How can a dilemma in fiction shape a moral choice in real life?**

Two readers may draw different lessons from the same story. Even if they agree on what it suggests, they may disagree about whether that lesson applies in a new situation.

Story2Belief investigates how narrative perspective, emotional tone and readers’ prior beliefs shape moral interpretation. It uses simulated readers to ask when an interpretation carries over to a new decision and whether that influence persists.

[Research design](docs/14-experiments.md) · [Methods](docs/13-methodology.md) · [Validation](docs/18-validation-plan.md)

## Research questions

- Which different moral interpretations can readers support with evidence from the same text?
- How do narrative features and reader characteristics interact during reading?
- When does a simulated reader apply a story’s moral reasoning to a new dilemma?
- Does that reasoning persist when the reader can no longer retrieve the story?

## Methods

1. **Analyse the text.** Natural language processing identifies characters, speech and events. Lexical measures track imagery and emotion. Large language models (LLMs) propose alternative moral interpretations and cite supporting passages.
2. **Check the interpretations.** Human annotators assess narrative features, the evidence for each interpretation and the comparability of the dilemmas.
3. **Simulate readers.** LLM agents receive different psychological traits and prior beliefs. Each reads a story, reflects on it and reports its interpretation and engagement using structured questions, including an adapted Story World Absorption Scale.
4. **Test moral transfer.** Controlled experiments compare decisions, confidence and reasons across parallel dilemmas. Multilevel models account for differences among readers, stories, dilemmas and repeated runs.

## Research framework

Before the experiment, researchers use the validated interpretations to select dilemmas with a similar moral conflict but different characters and events. The agent reads the story without being given the researchers’ preferred answer.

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

**What changes across the three assessments?** Each time, the agent chooses an action, rates its confidence and explains its choice. The study tests whether its judgement and reasoning move towards or away from each supported interpretation.

Each assessment uses a different dilemma. Item order is counterbalanced across agents. The delayed test allows access to the full story, only the agent’s earlier interpretation, or neither. Factual passages, no-story trials and unrelated dilemmas provide comparisons.

## Current development status

| Component | Available now |
|---|---|
| Narrative analysis | [Feature schema](src/story2belief/narrative/schema.py), [extraction prompt](src/story2belief/prompts/moral_extraction.prompt.md) and [worked examples](src/story2belief/prompts/moral_extraction.examples.py) |
| Simulated readers | [Profile definitions](src/story2belief/readers/profile.py), [reader–character similarity calculation](src/story2belief/readers/similarity.py) and [questionnaire design](docs/07-swas-adaptation.md) |
| Human annotation | [Validation plan](docs/18-validation-plan.md) |
| Immediate and delayed transfer | [Experimental protocol](docs/14-experiments.md) and [outcome definitions](docs/06-bridge-moral-transfer.md) |

The full reading simulation and transfer experiments are under development. The repository contains no empirical results yet. Agent responses alone cannot establish changes in human beliefs.

## Explore the project

[Documentation by topic](docs/README.md) · [Python modules](src/story2belief/) · [Tests](tests/) · [Citation](CITATION.cff)

To check the component schemas with Python 3.11+ and pytest installed, run `PYTHONPATH=src python -m pytest -q` from the repository root. No model credentials are needed for these tests.
