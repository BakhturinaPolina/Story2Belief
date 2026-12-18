# Story2Belief

### Modeling the Moral Impact of Literature with LLM-Based Agent Modeling

**How can a dilemma in fiction shape a moral choice in real life?**

Story2Belief is a doctoral research project at Johannes Gutenberg University Mainz. It investigates how narrative perspective, emotional tone and readers’ prior beliefs shape the moral conclusions readers draw from fiction. The project uses large language models (LLMs) to simulate readers and test whether they apply those conclusions to new dilemmas.

The repository contains the experimental design and a Python prototype. The prototype defines how to represent narrative features, reader profiles and moral dilemmas. The full reading simulation and transfer experiments are under development.

## Research design

A story can support several moral interpretations. To study how an interpretation carries over to another situation, the experiment must first establish which readings the text supports, then identify the one a simulated reader adopts.

![Narrative analysis and simulated reading inform the selection and assessment of parallel moral dilemmas.](docs/figures/framework.png)

### A. Narrative analysis

The planned pipeline identifies characters, events and speech, tracks shifts in perspective and emotional tone, and proposes alternative moral interpretations with supporting passages. Human annotators evaluate the textual evidence for each interpretation and check whether the new dilemmas pose comparable moral conflicts.

### B. Reader simulation

Each agent receives a profile that specifies psychological traits and prior beliefs. It reads the story without seeing the researchers’ interpretations, explains its own reading and answers questions about its engagement. This makes it possible to compare agents who read the same text but reach different conclusions.

### C. Moral transfer

Each agent responds to three parallel dilemmas, one before reading, one immediately afterwards and one after a delay. The dilemmas share a moral conflict but differ in characters and events. Their order varies across agents. Each response records a choice, confidence rating and justification.

The delayed assessment varies what the agent can retrieve — the story, its earlier interpretation or neither. Comparing these conditions helps distinguish the influence of rereading from the persistence of an earlier interpretation. The [experimental protocol](docs/14-experiments.md) describes the control conditions and planned comparisons.

## Run the prototype tests

Use Python 3.11 or later. From the repository root, install the package in a virtual environment and run the tests.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest -q
```

The tests check the component definitions without model credentials. No empirical results are available yet. The [validation plan](docs/18-validation-plan.md) describes the human judgments needed to evaluate the simulations.
