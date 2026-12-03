# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 1.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: ToT is a nice choice outside frameworks that only structure prompts

## Task 2
- Awarded: 0.5b
- Commentary: report is okay, it happens sometimes that prompt is not a factor; visualisation is missing

## Task 3
- Awarded: 0b
- Commentary: nothing submitted

## Task 4
- Awarded: 0b
- Commentary: nothing submitted

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: well-documented pipeline; the cost-aware bound are nice, my personal recommendation is doing calculations in token volumes rather than dollars, as this will enable you to be more robust towards providers, price changes, etc. (of course, if different nodes are powered by different models/providers, tracking would need to be per model/provider); usage of parser for .EML is nice; evaluation/execution results and discussed limitations are really nice, especially the detailed breakdown of the execution run into numbers; my personal favorite would be after each iteration of the feedback loop the output document was constructed, enabling us to look at how each iteration contributed to output quality; I appreciate the tests and breakdown of code into files, plus nodes have their own directory and per-node file; extra features of the output document I endorse - requirement type, priority basis (inferred), glossary, summary for traceability; nice that you let the model only choose line coordinates, this prevent issue when model would paraphrase texts; stabilize_keys is a nice touch that enables survival of requirements' identity across feedback iterations; nice that the reviewer agent also checks for missing candidates; caching and intermediate state persistance (snapshots) is a great way to save costs and make the whole system auditable
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |
