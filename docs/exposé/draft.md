# Modeling the Moral Impact of Literature with LLM-Based Agent Modeling

*Working draft of the doctoral exposé (Studienstiftung des deutschen Volkes,
Promotionsförderung). Source-of-truth for prose; conceptual docs in
`docs/00-…` through `docs/18-…` are referenced by number.*

---

## Abstract

Narratives have shaped human moral values for millennia, and in the digital
age, they spread faster than ever. Yet despite empirical evidence that
stories change attitudes, no method captures how this belief change unfolds
longitudinally. Laboratory studies are too short; ethical constraints block
indoctrination research; self-report surveys fail in censored societies.

This project closes that gap with an LLM-powered Agent-Based Modeling (ABM)
framework that simulates longitudinal narrative persuasion. Virtual
reader-agents, each with distinct psychological profiles (empathy,
transportability, need for affect), read, reflect, and update their moral
beliefs in response to stories. A parallel narrative-analysis pipeline
extracts persuasion-relevant features: perspective, emotional tone, moral
values, behavioral cues. Two experiments measure pre–post belief change and
moral-dilemma generalization, modeling the sleeper effect as episodic
memories harden into semantic beliefs.

The validated framework traces narrative transportation trajectories across
diverse reader profiles and historical corpora, generating model-based
evidence for persuasion theory. Practically, it offers tools for designing
more effective narratives in public health, climate communication, and
prejudice reduction, wherever stories need to move people.

**Key terms.** Literary Reception · Reader Psychology · Narrative
Persuasion · Agent-Based Modeling (ABM) · Large Language Models (LLM) ·
Computational Cognitive Modelling · Digital Humanities · Moral Cognition

---

## Relevance of the Topic

### The Story-Driven Mind

What if the most powerful technology for changing human minds is not
propaganda or social media, but a technology humans developed millennia
ago — a good story? Long before the invention of the alphabet, stories
taught communities what to fear, whom to care about, and which actions are
justified. We are not purely rational; we are story-driven beings whose
brains respond to fictional characters with genuine empathy. Neuroscience
confirms this: the same neural circuits fire whether we interact with real
people or follow a character’s journey. This neurological overlap explains
why we feel genuine heartbreak over fictional relationships and real
inspiration from imaginary heroes, and why stories lower our critical
defences, allowing their moral messages to slip in unnoticed.

The perception of any narrative involves three fully empowered actors.
The first is the artistic work itself, which sets a certain framework and
shapes our ideas. The second is the reader, who comes with their own
history, preferences, and unique modes of perception. The third is
society — a group of people invested with authority and resources who can
not only impose but actively propagate interpretations that serve their
interests. It is precisely the interaction of these three actors that
determines how we understand and perceive literary works.

This triadic structure is most visible in literature-centric cultures,
where reading is never purely a personal affair. In such societies, the
literary canon occupies a position akin to sacred scripture: politicians
know that creating a compelling narrative means people will follow, and
that complex stories can be simplified by imposing a single “correct”
interpretation, most effectively from childhood, through school curricula.
Ironically, both contemporary societies, like modern-day Russia, and
classical antiquity, where Homer’s works were part of the school
curriculum, serve as vivid illustrations of such literature-centricity,
where the state-sanctioned canon has historically operated as a tool of
ideology.

Crucially, narrative does not operate without limits. The readers are
never passive recipients: they are co-creators of interpretations who
ultimately decide which version to accept, reject, or reinterpret on their
own terms. A good story can be both remedy and poison.

History testifies to this power. Uncle Tom's Cabin is credited with
galvanising opposition to slavery; Steinbeck's The Grapes of Wrath forced
public attention onto migrant workers, triggering congressional hearings;
Solzhenitsyn's accounts of the Gulag exposed Stalinist brutality to the
world. The fact that authoritarian regimes consistently respond to
literature with censorship, imprisonment, and book-burning is not
incidental. It is a recognition, however brutal, that stories can
destabilise ideology. From Soviet samizdat to contemporary digital
dissidence, citizens have risked their freedom to circulate forbidden
texts precisely because narratives move people in ways that statistics
and argument cannot.

The internet accelerates the spread of narratives, amplifying both
information and propaganda . Meanwhile, people increasingly consult AI for
personal ethical advice, often overlooking that such models recombine
human writing, from ancient myths to modern tweets, to reflect a
synthesised collective morality. As stories proliferate at the speed of
light, the humanities faces a critical challenge: understanding how
influential narratives rewire our moral compass.

---

## Problem Statement, Research Questions, and Innovation

### The Methodological Gap in Narrative Persuasion Research

Surveys and lab experiments have taught us a lot, but they can’t capture
all aspects of narrative persuasion phenomenon. Real belief change doesn’t
happen in a vacuum or overnight. Lab studies isolate variables in
controlled settings, but that makes it hard to see how stories affect
people in real life, over time. Surveys tell us what people say they
believe, but not how or why those beliefs shift after reading fiction.

Although empirical evidence confirms that reading changes attitudes, a
significant gap remains in our understanding of how this occurs
dynamically over time. Current methods cannot capture the full complexity
of real-world reading: belief change does not occur in a vacuum or
overnight . Laboratory studies isolate variables in short, controlled
sessions, making it logistically impossible to observe how long-form
series such as Harry Potter shape generational worldviews. Ethical and
practical barriers further prevent longitudinal indoctrination studies or
the examination of state-approved literary canons in authoritarian
contexts. Self-report surveys in heavily censored societies are likewise
unreliable due to systematic self-censorship.

### The Proposed Solution

What we need are tools that simulate the messy, emotional, and social
nature of real-life storytelling. That’s where a new method comes in:
LLM-powered Agent-Based Modeling. Agent-Based Modeling traditionally
creates virtual populations to study how individuals with different traits
behave and respond to stimuli. Now, by using large language models as the
"brains" of virtual readers, we can simulate how real people actually
think, feel, and change when encountering narratives, creating digital
humans who can genuinely experience stories and emerge transformed, like
flesh-and-blood readers.

This model creates a digital laboratory that tackles narrative persuasion
from both sides of the equation: story features and reader psychology
(Green & Brock, 2000; Busselle & Bilandzic, 2009). Instead of recreating
the full complexity of the human mind, it focuses on what matters most:
how elements like tone, realism, and perspective interact with a reader's
mindset (Hartung et al., 2016). The system creates virtual readers with
varied psychological profiles, while LLMs break stories down into
measurable features like emotional tone, vivid detail, character realism,
and narrative perspective. By matching these story fingerprints to agent
traits, the model estimates each narrative's persuasive potential.

### Innovation and Contribution

This project introduces LLM-powered Agent-Based Modelling (LLM-ABM).
Whereas traditional ABM creates virtual populations using simple,
inflexible rules, LLM-ABM uses Large Language Models as the cognitive
“brains” of virtual reader-agents. Pioneering work has demonstrated that
LLM agents can simulate plausible human social behaviours, forming
memories and beliefs within virtual environments. This project builds on
these foundations to create a digital laboratory capable of studying the
dynamic interaction between story and psychology at a scale previously
unattainable, bridging the humanities, cognitive science, and artificial
intelligence.

The innovation is threefold. First, the project treats the reading
process as a dynamic simulation: when a reader encounters a literary
text, they first become immersed based on the text’s quality and their
own transportability; initial interpretation then forms in proportion to
that immersion level; and over time, source tags fade and story-consistent
beliefs become personally owned through the sleeper effect . Second, by
varying agents’ psychological profiles, transportability, critical
thinking, and prior moral baseline, the model can identify the critical
thinking thresholds at which narrative persuasion fails and resistance
emerges.

What makes this approach powerful is its precision and flexibility. It
supports experimentation across many types of narratives, from clear-cut
moral tales to murky, ambiguous ones, and allows researchers to observe
how different psychological profiles respond. Instead of relying solely on
lab experiments or self-report surveys, this research introduces a tool
for exploring how belief change unfolds over time, in rich, emotionally
driven ways. It’s a new way to understand an old truth: stories change
us, but only if we’re ready to be moved.

### Research Questions

1. **[Narrative Features × Reader Traits]** — How do specific narrative
   features (perspective, emotional tone, vividness) interact with
   individual reader traits (transportability, need for affect, empathy)
   to produce differential belief change in LLM-based virtual
   reader-agents?
2. **[Generalisation and Sleeper Effect]** — Under what conditions do
   narrative-induced moral shifts generalise beyond the original story
   context — and how does source-tag fading (the “sleeper effect”) operate
   in simulated agent memory?
3. **[Validation and Replication]** — To what extent can LLM-based ABM
   replicate patterns of narrative persuasion observed in empirical
   human-subject studies?

### Central Hypothesis

An LLM-powered Agent-Based Modelling framework, in which agents are
parameterised with empirically validated psychological profiles and
exposed to narratives annotated for psychologically relevant features,
will produce differential patterns of moral belief change that are
consistent with the predictions of narrative persuasion theory, and will
thereby provide a valid simulation tool for studying how literature
shapes moral worldviews at individual and collective scales.

This hypothesis is falsifiable: if agent behaviour fails to align with
established empirical findings (e.g., if high-transportability agents
show less belief change than low-transportability agents after exposure
to highly vivid narratives), the framework requires fundamental revision.
Alignment with empirical benchmarks is the primary validation criterion,
and known limitations of LLMs as cognitive proxies, particularly with
respect to Theory of Mind inference (Lombardi & Lenci, 2025), are treated
as explicit constraints on the scope of claims, not as disqualifying
defects.

---

## Theoretical Background

### Narrative Transportation and Persuasion

Contemporary research on narrative persuasion centres on **narrative
transportation** — the experiential state in which a reader becomes so
absorbed in a story that attention to the immediate environment recedes,
mental imagery intensifies, and the reader's emotional and cognitive
resources are reallocated to the story world (Green & Brock, 2000;
Gerrig, 1993). Transportation is consequential because it suppresses the
counterarguing that ordinarily resists persuasive communication: when
readers are inside the story, story-consistent beliefs are processed as
discoveries about the world rather than as claims to be evaluated
(Slater & Rouner, 2002; Green, 2004). Across a meta-analysis of 132
effects, van Laer, de Ruyter, Visconti, and Wetzels (2014) found a robust
positive association between transportation and shifts in attitudes,
beliefs, and behavioural intentions, with story-related affective response
and identification with characters as the strongest mediators.

Transportation does not act in isolation. Identification with a
protagonist (Cohen, 2001; de Graaf et al., 2012), self-referencing
(Escalas, 2007; de Graaf, 2014), and **experience-taking** — the
temporary adoption of a character's identity and outlook (Kaufman & Libby,
2012) — together convert immersion into durable change in self-concept
and judgement. Kuijpers, Hakemulder, Tan, and Doicaru (2014) decompose
the absorbing reading experience into four facets captured by the
**Story World Absorption Scale (SWAS)**: attention, emotional engagement,
mental imagery, and transportation. These facets are not interchangeable;
a vivid landscape can produce strong mental imagery without strong
character-mediated emotional engagement, and the two routes have distinct
persuasive consequences (Busselle & Bilandzic, 2008, 2009). The SWAS
therefore provides the field with an instrument of sufficient granularity
to ask not only *whether* a reader was absorbed but *which dimensions* of
absorption did the persuasive work.

Cognitive-neuroscientific findings reinforce the construct. Reading
narrative fiction recruits brain networks associated with mentalising and
social cognition — the same systems that humans use to attribute
intentions and emotions to real people (Mar, 2011; Mar, Oatley, &
Peterson, 2009; Zunshine, 2006). Individual differences in this
fiction-simulation response are detectable at the neural level (Nijhof &
Willems, 2015) and track behavioural markers of literary engagement
(Jacobs & Willems, 2017). The traditional view of fiction as
epistemically inert is hard to maintain in light of this evidence: even
when readers know the story is invented, they encode propositions from it
into long-term semantic memory and later treat them as facts about the
world (Marsh & Fazio, 2006). Narrative transportation, in short, operates
as a gateway through which stories reshape moral values, and is therefore
the central construct of this project.

### Individual Differences in Narrative Susceptibility

Readers are not equally susceptible to story-based persuasion. The
strongest reader-side moderator is **transportability**, the stable
disposition to become transported across many texts (Mazzocco, Green,
Sasota, & Jones, 2010); van Laer et al. (2014) report a meta-analytic
association of ρ ≈ .30 between transportability and transportation in
specific reading episodes. **Need for affect** (Appel & Richter, 2010)
mediates persuasion via transportation; **need for cognition** (Zwarun &
Hall, 2012) is associated with more critical processing of the same
materials; trait **empathy** and **sensation seeking** independently
predict transportation across genres (Thompson, Vorderer, & Hall, 2018).
**Prior familiarity** with topic, genre, or lived experience adds a
further moderator (Green, 2004; van Laer et al., 2014, ρ ≈ .21), and
*perceived* similarity to a protagonist predicts identification and
transportation better than raw demographic match (Cohen, Tal-Or, &
Mazor-Tregerman, 2018; Ooms, Hoeks, & Jansen, 2019).

Stories differ not only in how strongly they engage readers but in *what*
they engage them about. **Moral Foundations Theory** (Graham, Haidt, &
Nosek, 2009; Haidt, 2012) provides a principled taxonomy of the moral
dimensions a narrative can target — care/harm, fairness/cheating,
loyalty/betrayal, authority/subversion, and sanctity/degradation — and
individuals differ in baseline sensitivity to each. A morally charged
story is therefore a *match problem*: its persuasive yield depends on
which foundations it activates, with what vividness and conflict
intensity, and how those foundations relate to the reader's baseline
profile.

This heterogeneity is precisely what an agent-based model is suited to
capture. By instantiating virtual readers with literature-constrained
distributions over transportability, need for affect and cognition,
empathy, sensation seeking, prior familiarity, and a baseline
moral-foundations profile (see [`docs/09-reader-trait-schema.md`](../09-reader-trait-schema.md)),
the framework can systematically vary one set of parameters while holding
the other fixed — including the identification of critical-thinking
thresholds at which resistance to ideological internalisation emerges.
The synthetic cohort is treated as a **theory-informed simulation
instrument**, not as a population proxy; this distinction is taken up in
the Methods.

### LLM Agents as Cognitive and Social Simulators

The viability of the proposed framework rests on the empirical claim that
large language models, when wrapped in an appropriate cognitive
architecture, can serve as tractable simulators of the processes
narrative-persuasion theory describes. Three lines of evidence support
this claim.

First, LLMs reproduce a wide range of classical findings from cognitive
and social psychology when used as synthetic participants in behavioural
studies (Aher, Arriaga, & Kalai, 2023; Argyle et al., 2023). Their
outputs are not identical to human ones, but the *patterns* of effects —
direction, ordinal structure, and interaction shape — are often preserved,
which is the level at which the present project's hypotheses operate.
Second, LLM agents embedded in memory-and-reflection architectures display
realistic social dynamics: emergent routines, social influence, and
herding behaviour (Park, O'Brien, Cai, Morris, Liang, & Bernstein, 2023;
Chuang et al., 2024; Gao et al., 2024). Third, the **Generative Agents**
framework (Park et al., 2023) and Google DeepMind's **Concordia**
(Vezhnevets et al., 2023) provide mature open-source scaffolding for the
agent capacities this project requires — episodic memory, periodic
reflection, planning, and grounded action in a simulated environment —
without committing the researcher to a specific underlying LLM.

Equally important are the limits. LLMs show systematic failures on strict
theory-of-mind probes (Lombardi & Lenci, 2025; Ullman, 2023), exhibit
prompt-induced response biases, and lack the developmental and embodied
history that shapes human moral cognition. The present project treats
these limits explicitly: validation proceeds on three levels — annotation,
simulation, and theoretical (see [`docs/18-validation-plan.md`](../18-validation-plan.md))
— and the framework's claims are scoped to patterns of *relative* belief
change as a function of text features and reader traits, not to point
predictions about any specific human group. With those scope conditions
in place, LLM-based agents offer something no existing method does: a
controllable, reproducible, longitudinal substrate in which the same text
can be re-read by the same reader-profile under counterfactual prompts,
and the same reader can be exposed to systematically perturbed versions
of the same story.

### From Construct to Operationalisation

Three theoretical commitments organise the methodology that follows.
(i) **Narrative influence is a process, not an outcome**: it unfolds
through immersion, interpretation, and consolidation, and any model that
collapses these stages will miss the **sleeper effect** by which
story-tagged episodic memories are reabsorbed into general semantic
belief (Appel & Richter, 2007; Brady, Crockett, & Van Bavel, 2020).
(ii) **Text and reader are structured inputs**, not bags of words: the
narrative-analysis pipeline characterises each text along six
absorption-relevant feature families plus a separate moral-framing
family before any agent reads it (see
[`docs/04-narrative-pipeline.md`](../04-narrative-pipeline.md),
[`docs/08-narrative-feature-schema.md`](../08-narrative-feature-schema.md));
the reader is characterised along the trait schema discussed above.
(iii) **Moral transfer is the dependent variable** that distinguishes
mere recall from persuasion: the test is not whether an agent can
summarise the story but whether it now reasons differently about a new
but morally proximate dilemma (see
[`docs/06-bridge-moral-transfer.md`](../06-bridge-moral-transfer.md),
[`docs/10-dilemma-design.md`](../10-dilemma-design.md)). These three
commitments map directly onto the three layers of the framework described
in the next section.

---

## Research Status and Own Preparatory Work

### State of the field

The four bodies of work that this project bridges have each matured
independently. **Narrative persuasion research** has accumulated thirty
years of converging evidence on transportation, identification, and
individual-difference moderators, culminating in the van Laer et al.
(2014) meta-analysis and the Story World Absorption Scale (Kuijpers et
al., 2014). **Computational narratology** has, in the last five years,
moved from hand-engineered features to LLM-driven structured extraction:
Piper and Bagga's (2024) ACL/WNU annotation scheme demonstrates that
narrative-discourse features (dialogue, entities, tense, emotionality,
conflict, eventfulness) can be reliably elicited across eighteen genres,
and Hobson et al. (2024) show that staged LLM prompts can surface
story-level moral propositions in a way that is comparable to expert
coders. **Moral cognition** has converged on Moral Foundations Theory
(Graham, Haidt, & Nosek, 2009) as a workable taxonomy, now embedded in
text classifiers such as MoralBERT (Preniqi et al., 2024). **Generative
agent-based modelling** is the youngest contributor: Park et al. (2023)
introduced the memory-and-reflection architecture that makes long-horizon
LLM agents tractable; Vezhnevets et al. (2023) released Concordia as a
reusable substrate; Aher et al. (2023), Argyle et al. (2023), Gao et al.
(2024), and Chuang et al. (2024) have begun to map the conditions under
which LLM agents reproduce classical findings in cognitive and social
psychology. No published work to date couples a structured
narrative-feature pipeline with a heterogeneous LLM-agent cohort and a
moral-transfer probe; the present project occupies precisely that gap.

### Own preparatory work

Over the past months I have built the conceptual, methodological, and
technical foundations of the project to the point where the three-month
prototype can begin on the first day of funding. The artefacts are all
versioned in the project repository (`Story2Belief/`) and are summarised
here by deliverable.

**Conceptual specification.** Eighteen short design documents in `docs/`
cover, in order: vision and scope (`00`), the three-layer architecture
(`01`), the three-month prototype roadmap (`02`), the three-year
dissertation plan (`03`), each layer's pipeline (`04`–`06`), the SWAS
adaptation for AI readers (`07`), the data contracts for narrative
features (`08`) and reader traits (`09`), the dilemma-design protocol
(`10`), data sources (`11`), the tool-and-reference appendix (`12`), the
draft methodology (`13`), the two experiments (`14`), risk register
(`15`), ethics and positionality (`16`), a project glossary that keeps
empathy, sympathy, identification, transportation, and transportability
formally distinct (`17`), and a three-level validation plan (`18`). Four
Architecture Decision Records (`docs/decisions/0001`–`0004`) lock in the
non-trivial methodological choices: `uv` as the package manager,
Concordia as the agent substrate, the Story World Absorption Scale as
the self-report layer, and a deliberately bounded prototype scope (two
contrasting texts, twenty to fifty reader-agents, one transfer task).

**Theory synthesis.** A literature review of more than forty primary
sources is encoded in `docs/12-tools-and-resources.md` and in the
project's `references.bib`. The synthesis distils the reader-side
literature into a compact `ReaderProfile` schema with three roles —
narrative-susceptibility traits, a Pseudo-Big Five dispositional vector,
and contextual variables (`docs/09`); the text-side literature into six
absorption-relevant feature families plus a separate moral-framing family,
with operational definitions (`docs/04`, `docs/08`), and the persuasion
constructs into a controlled vocabulary that is used identically in
prose, in code, and in prompts (`docs/17-glossary.md`).

**Tool survey and integration plan.** For every layer, the open-source
tool stack is selected and justified: **BookNLP** for character /
coreference / quote / event tagging; Google's **`langextract`** for
source-grounded LLM extraction (morals, scenes, POV, traits); Jacobs's
**SentiArt** for valence / arousal / Emotion-Potential and the
evidence-backed Pseudo-Big Five character profiles; **Vera** (Liu et al.,
2023) as an optional plausibility diagnostic and **`deberta-v3-large-mnli`**
as an optional contradiction-density diagnostic (both reviewed in context,
not core features); **MoralBERT** for foundation scoring; **Concordia** for
agent memory and reflection; **`sentence-transformers/all-MiniLM-L6-v2`** for
justification-embedding similarity. Four Mitchins HuggingFace
classifiers (plot arc, literary tone, literary sophistication) are
registered as optional Layer-1 enrichments, gated on local validation.
LIWC-22 has been evaluated and explicitly excluded for the prototype
with a documented rationale.

**Data acquisition.** Three external corpora used by the Layer-3 bridge
have been fetched into `data/external/` against pinned commit hashes
and recorded in a reproducible `fetch_manifest.json` (fetched 2026-05-18):
`thu-coai/MoralStory` (commit `fb6f2f89…`), `demelin/moral_stories`
(commit `76ec822f…`), and `davidghobson1/llm-story-morals` (commit
`d05e6618…`). The fetcher itself — `scripts/fetch_external_data.py` —
implements a deterministic dataset registry, dry-run mode, and manifest
output so that any later researcher can re-acquire byte-identical
corpora.

**Code scaffolding.** The Python package `src/story2belief/` is laid
out with one sub-package per layer (`narrative/`, `readers/`, `bridge/`)
plus shared utilities (`llm/`, `prompts/`, `viz/`, `utils/`, `config.py`).
Each sub-package has typed schema placeholders, module stubs, and
docstrings cross-referenced to the relevant doc. Configurations for the
narrative corpus, instruments (SWAS items, SentiArt seed words), reader
profiles, and the prototype experiment live under `configs/`. The
project follows a small set of standing conventions — Python 3.11+,
type hints, dataclasses or pydantic for schemas, `logging` rather than
`print`, `pytest` for tests, `ruff` for lint and format — documented in
`AGENTS.md` and the `.cursor/rules/` directory so that contributors and
AI coding assistants follow the same protocol.

**Prototype work plan.** The three-month roadmap
(`docs/02-prototype-roadmap-3mo.md`) decomposes into twelve weekly
deliverables across three phases: Weeks 1–4 build the
narrative-analysis pipeline on two contrasting short stories;
Weeks 5–8 produce a synthetic cohort of twenty to fifty reader-agents
with empirically constrained trait profiles; Weeks 9–12 wire the
pre/post moral-dilemma bridge end-to-end and deliver five
committee-facing outputs (schema diagram, narrative-feature table,
synthetic-cohort table, post-reading moral-shift plot, methods memo
with failure cases and next steps).

**Three-year dissertation plan.** `docs/03-three-year-plan.md` phases
the dissertation as Year 1 (build and validate the pipeline; methods
paper; preregistered simulation protocol), Year 2 (systematic factorial
simulation studies; two papers on text-feature and reader-trait
effects), and Year 3 (longitudinal effects, the sleeper effect, and
literary-vs-non-literary controls; capstone paper on long-term moral
transfer; thesis chapters). Cross-cutting commitments — open
methodology, negative controls, theory grounding — are made explicit
so that every new variable can be defended against the construct-
inflation risk identified in `docs/15-risks-and-mitigation.md`.

The cumulative effect of this preparation is that the riskiest part of
the project — *can these tools be made to talk to each other at all?* —
has already been derisked at the design level. The funded period can be
spent on the questions the project actually exists to answer.

---

## Methods and Provisional Structure

The methodology is summarised below; the canonical design documents in
`docs/04`–`06`, `docs/08`–`10`, and `docs/13`–`18` carry the full
specification.

### Overview of the Framework

The framework models narrative persuasion as the interaction of two
structured inputs — *text* and *reader* — linked by a moral-transfer
test, rather than as a black-box prompt-and-classify mapping. The
system is organised as a **three-layer pipeline** with a typed data
contract between each layer.

```text
Layer 1 — Narrative-analysis pipeline
    Text  →  NarrativeFeatures   (6 absorption-relevant families +
                                  moral framing + character profiles)

Layer 2 — AI-reader pipeline
    ReaderProfile × NarrativeFeatures  →  ReadingResponse
                                          (adapted SWAS self-report,
                                           perceived realism,
                                           character alignment + similarity,
                                           moral-uptake confidence,
                                           interpretation)

Layer 3 — Moral-transfer bridge
    NarrativeFeatures + ReadingResponse + pre/post dilemmas
                                       →  TransferDeltas
                                          (Δchoice, Δconfidence,
                                           justification similarity)
```

The reading process inside Layer 2 unfolds in three theoretically
motivated stages: (i) **initial immersion**, in which the agent becomes
absorbed as a joint function of text-side vividness and the agent's
transportability; (ii) **interpretation formation**, in which the
agent's verbalised moral uptake is conditioned on its immersion level;
and (iii) **memory consolidation**, in which episodic story-tagged
representations decay into source-free semantic belief — the
computational operationalisation of the *sleeper effect* (Appel &
Richter, 2007).

Three architectural commitments make the framework debuggable in
practice. (a) **Independent layers**: each layer can be unit-tested
with mocked inputs from the previous one. (b) **Independent
variation**: Experiment 1 fixes Layer 1 and varies Layer 2 trait
inputs; Experiment 2 fixes Layer 2 and varies Layer 1 features.
(c) **Substitutability**: any layer's tools can be swapped for a
competing implementation without touching the others, as long as the
schema holds. Provenance — config path, git SHA, prompt versions,
model id, seed — is recorded alongside every output artefact so that
runs are reproducible bit-for-bit modulo LLM nondeterminism (which is
suppressed by `temperature=0` for structured outputs).

### Component A — Narrative-Analysis Pipeline (Layer 1)

The narrative pipeline turns each text into an interpretable
`NarrativeFeatures` record. Tools are deliberately complementary,
not redundant. **BookNLP** handles the deterministic surface layer —
who is mentioned, who said what, where, when — including named-entity
recognition, character clustering, coreference resolution (big-model
F1 ≈ 79.0), quote attribution, supersense tagging, and event tagging
(F1 ≈ 74.1). **`langextract`** (Google, Apache 2.0) handles
LLM-driven structured extraction with **source grounding**: every
extracted entity carries a `char_interval` that locates it precisely
in the source text. **SentiArt** (Jacobs, 2019) computes valence,
arousal, and Emotion-Potential at word, scene, and story level, and
projects each major character into an evidence-backed five-dimensional
Pseudo-Big Five space. **Vera** (Liu et al., 2023) and
**`deberta-v3-large-mnli`** are retained only as optional diagnostics
(short-proposition plausibility and within-text contradiction density,
respectively), reviewed in context rather than used as core features.

A guiding distinction organises the schema: **text features are potential
antecedents of the reading experience; SWAS dimensions are reader-response
outcomes.** The primary taggers feed **six absorption-relevant feature
families** followed by a separate **moral-framing family**: (1) narrative
perspective and character access (focalisation, interiority, protagonist
salience, goal clarity); (2) imagery affordances (concreteness, sensory
detail, setting specificity); (3) affective dynamics (valence and
Emotion-Potential arcs, peaks, character-linked cues); (4) plot dynamics and
attentional pull (eventfulness, conflict, tension, changes in stakes); (5)
narrative coherence (causal and motivational coherence, continuity,
world-rule consistency); (6) perceived-realism affordances (text-side
plausibility and recognisability cues); and, separately, (7) moral framing —
candidate propositions with Moral-Foundations scores, explicitness, and
source passages. Major characters additionally carry an evidence-backed
Pseudo-Big Five vector that shares a common dispositional space with reader
profiles. The full operational definitions and output fields are in
`docs/04-narrative-pipeline.md` and `docs/08-narrative-feature-schema.md`.

Moral propositions are extracted using staged prompts adapted from
Hobson et al. (2024); each proposition carries a confidence score, an
ambiguity score, and a grounded source span, so that competing
candidate morals — which short stories regularly contain — are
preserved rather than collapsed into a single label. This is the
operational answer to the moral-ambiguity risk recorded in
`docs/15-risks-and-mitigation.md`.

### Component B — Virtual Reader-Agent Design (Layer 2)

Each agent is initialised from a compact `ReaderProfile` with three
distinct roles (`docs/09-reader-trait-schema.md`). **Narrative-
susceptibility traits** capture how an agent responds to narratives:
**transportability** (Mazzocco et al., 2010), **trait empathy**
(Thompson et al., 2018), **need for affect** (Appel & Richter, 2010),
and **need for cognition** (Zwarun & Hall, 2012). A **Pseudo-Big Five**
vector (openness, conscientiousness, extraversion, agreeableness,
emotional stability) provides a common dispositional space shared with
literary characters — a parameterised behavioural disposition in the
sense of Jacobs (2019), *not* a claim of genuine personality.
**Contextual variables** cover genre and topic familiarity, a baseline
moral-foundations profile for Layer-3 deltas, and optional
habitual-reading traits (sensation seeking, reading exposure). All
scalar traits use a 1–7 scale. Reader values are assigned
experimentally, whereas character values are inferred from the text; a
**source-memory-decay** parameter is kept for the Year-1 sleeper-effect
manipulation.

The cohort sampler (`readers/cohort.py`) draws twenty to fifty agents
from theory-constrained ranges and deliberately includes extreme and
matched-vs-mismatched reader–character contrasts so that trait- and
similarity-driven differences become visible at small N. For each
(text, reader) pair, the reading loop executes five steps: (1) receive
the full text plus a structured summary and the relevant slice of
`NarrativeFeatures`; (2) compute per-character reader–character
similarity as a normalised weighted Manhattan distance over the two
Pseudo-Big Five vectors, `similarity = 1 − Σ wⱼ|rⱼ−cⱼ| / (Σ wⱼ × 6)`,
which is treated as a *predictor* rather than an identification score;
(3) reflect — produce a brief private interpretation; (4) self-report
on the **adapted Story World Absorption Scale** (attention, emotional
engagement, mental imagery, transportation), with Story2Belief
extensions — perceived realism, per-character alignment and perceived
similarity, and moral-uptake confidence — stored separately and
explicitly labelled as *not* part of the validated SWAS; and
(5) verbalise the moral lesson with a confidence rating. The
computed-similarity vector is injected into the SWAS prompt as a hint
but does not *force* the rating, following Cohen et al. (2018) and
Ooms et al. (2019); this lets the project test whether structural
similarity actually predicts the agent's subjective response. Items are
loaded from `configs/instruments/swas.yaml`; the adapted scale uses 0–10
probabilistic ratings rather than the original −3..+3 Likert to give
stochastic LLM outputs room to vary.

### Component C — Moral-Transfer Bridge (Layer 3)

The bridge is the conceptual heart of the project. For each (text,
reader) pair, the moral propositions extracted by Layer 1 are mapped
onto a Moral-Foundations profile via MoralBERT. From the dilemma
corpora — `thu-coai/MoralStory`, `demelin/moral_stories`, and
`davidghobson1/llm-story-morals` — a post-reading dilemma is selected
that is *morally proximate* to the source (high cosine similarity in
foundation space) but *surface-dissimilar* (low embedding similarity
to the source text). The same agent answers a matched dilemma before
reading and after reading; three outputs are computed:

- `delta_choice` — change in chosen option (categorical).
- `delta_confidence` — signed change in stated confidence.
- `justification_similarity` — cosine similarity between the
  embedding of the agent's post-reading justification and the
  embedding of the story's extracted moral proposition (computed
  against the grounded source span where available).

This third measure makes "the agent now reasons more like the story
would recommend" computable in a principled way. Pre- and
post-reading dilemmas are matched on foundation profile but
deliberately *different* texts, so the design rules out mere recall
and isolates the *generalisation* of moral attitudes that the project
exists to study.

### Experiment I — Narrative Features × Agent Traits → Belief Change

**Question.** How do text features (POV, vividness, realism, conflict
intensity, moral explicitness) and reader traits (transportability,
empathy, NFA, NFC) interact to predict immediate belief change on a
moral dilemma?

**Design.** Factorial. Texts that vary in POV, realism, conflict, and
moral explicitness, crossed with agents drawn from theory-constrained
trait ranges. Two control conditions: a non-narrative passage with
the same explicit moral content (factual prose) and a no-story
baseline (cold post-test).

**Outcome measures.** Pre/post `delta_choice`, `delta_confidence`,
and `justification_similarity`. SWAS scores act as the mediator.

**Hypotheses.** H1: High-transportability agents shift more on vivid
first-person narratives than on flat third-person narratives.
H2: High-NFC agents are less moved by emotional appeals and more
responsive to explicit moral framing. H3: The non-narrative control
produces smaller transfer than the narrative even when explicit
moral content is matched.

### Experiment II — Moral Generalisation and the Sleeper Effect

**Question.** Does narrative-induced moral shift generalise to new
dilemmas, and does it persist or grow as source memory fades?

**Design.** Two phases. *Generalisation*: the same agents read a
story and answer dilemmas at varying distance in foundation space
from the source. *Sleeper*: a delayed re-test in which source memory
is artificially weakened via a memory-decay manipulation on the
agent, while semantic content is retained.

**Outcome measures.** The Experiment-1 outputs, plus
`delta_over_delay = post_delay − post_immediate`.

**Hypotheses.** H4: Effects are larger on dilemmas that share a
foundation profile with the source than on unmatched dilemmas.
H5: Belief shift on matched dilemmas does not decay, and may grow,
as source memory weakens — a computational analogue of Appel &
Richter's (2007) sleeper effect.

### Corpus and Materials

The 3-month prototype uses **two contrasting short stories** — one
fairy tale and one realistic short story — selected to maximise
variation along realism, story-world distance, and moral explicitness
(ADR-0004). A **non-narrative control passage** with matched length
and explicit moral content is added for Experiment 1. Text choices
are registered in `configs/narrative_corpus.yaml`; raw texts live in
`data/raw/` and are gitignored. Year 1 expands the corpus along
genre and moral-explicitness axes; the Russian-language patriotic
canon, central to the long-term research interest, is held to extra
ethical review (`docs/16-ethics-and-positionality.md`) and is not
part of the prototype.

The Layer-3 dilemma corpora — `MoralStory`, `Moral Stories`, and
`llm-story-morals` — are already fetched at pinned commits and listed
in `data/external/fetch_manifest.json`. The **Story World Absorption
Scale** (Kuijpers et al., 2014) is used with citation; the
authoritative R scoring + CFA script published on OSF (`mhvtb`) is
ported to Python (`semopy` or `factor_analyzer`) and applied to
synthetic responses as a manipulation check (Week 8 of the prototype).

### Validation Strategy

Validation is layered. **Annotation-level**: hand-annotate POV,
eventfulness, realism, and one candidate moral on the prototype
texts, and compare against pipeline outputs; rerun moral extraction
under two temperatures or prompt variants and report
Krippendorff-style agreement. **Simulation-level**: verify that
trait → SWAS-response correlations have the expected sign and ordinal
structure (higher-empathy agents should report higher emotional
engagement; higher-transportability agents should report higher
transportation), and that the fairy tale produces qualitatively
different feature profiles from the realistic short story.
**Theoretical-level**: confirm qualitative match to published
narrative-persuasion regularities — higher transportation predicts
larger transfer (Green & Brock, 2000); high-NFC readers shift less
under emotional appeals (Cacioppo & Petty / NFA-NFC literature); the
non-narrative control yields smaller transfer than the narrative
even with matched explicit content. **Reproducibility-level**: every
artefact in `data/processed/` is paired with a `*.meta.json`
recording config path, git SHA, prompt versions, model id, and seed,
in keeping with the project's data-conventions rule.

A negative result — for example, a failure of the trait → SWAS
correlation to recover — would be reported as such; following the
project's standing commitment, **systematic divergence from the
empirical benchmarks is itself a finding** about LLM-based reader
simulation, not a disqualifying defect. The full plan is in
`docs/18-validation-plan.md`.

---

*Sections still to draft for the full Studienstiftung exposé:*

- *Schedule and Work Plan* — derive from `docs/02-prototype-roadmap-3mo.md`
  (Weeks 1–12) and `docs/03-three-year-plan.md` (Years 1–3).
- *Reference List* — render from `docs/references.bib`.
