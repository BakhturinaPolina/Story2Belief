# Methods and analysis

The study asks whether a computational framework can represent several evidence-based readings of a story and track how an agent applies them in other situations.

## Text and interpretation

Use BookNLP for characters, coreference, quotations and events. Combine lexical concreteness measures and SentiArt affect scores with structured LLM judgements about perspective, imagery, emotion, plot, coherence and realism cues. Analyse moral framing separately.

Identify the conflict, agents and resolution before eliciting candidate interpretations. Preserve alternatives and their supporting passages. Compare the outputs with [independent human annotations](18-validation-plan.md).

## Reader simulation

Vary traits, prior beliefs and familiarity across LLM agents. Compute reader–character similarity from their trait profiles. Measure reported alignment separately. Collect reflection, four adapted absorption dimensions and moral interpretation during the [reading procedure](05-reader-pipeline.md).

## Statistical analysis

Use crossed multilevel models for repeated judgements, confidence and justification alignment. Model variation among reader profiles, texts, dilemma items and repeated runs. Test interactions between text features and reader characteristics. Compare changes across exposure conditions, moral proximity and retrieval access. Account for item order.

Assess whether reported attention, emotional engagement, imagery and transportation help explain differences in transfer. Report variability across model runs and sensitivity to prompt and model choices.

[Experiments](14-experiments.md) · [Documentation](README.md)
