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

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: nice that you first drafted a simple comparison, the explored into detail, leading to refined comparison

## Task 2
- Awarded: 1.5b
- Commentary: great that you revisited the ADR until satisfaction; the ADR features nice extra parts like the flows and 'Architectural commitments and reliability requirements'; the reasoning behind decision should be explicitly communicated along with the decision; in your case there is at least some info on this in the comparison table; I appreciate that the ADR remains in Proposed status

## Task 3
- Awarded: 2b
- Commentary: the skill should enable you to achieve similar results with less effort - less complicated prompts, less/same human interactions, from your report this was achieved; the shortcomings of the output can be ammended by refining the skill; the potential drop of human understanding is a valid concern - any simplification might lead to human's 'deskilling'; the question is whether the task of creating ADR is meant to lead to the ADR or human's understanding - and answer may depend on circumstances; the skill itself looks good, great that you included the Review and Revise section; furthermore, you can also enable quality control gates with runnable code; YAML is a nice touch; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 3.25b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice; nice touch about .git cleanup

## Task 2
- Awarded: 0.75b
- Commentary: great that you make use of AST for source codes, and also that you are mindful about specific language constructs (nested functions, decorators, ...); note that non-code files can also be useful and should be included as well

## Task 3
- Awarded: 1.5b
- Commentary: cool that you used an embedder model - exactly what we'd want to see here; for storage, a vector database would have let you to try something new

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice

## Task 5
- Awarded: 0b
- Commentary: nothing submitted

## Bonus 1
- Awarded: 0b
- Commentary: nothing submitted

# Week 08 Dissecting
- Awarded: 3.5b out of 5b
- Commentary: task 2 - the way the screenshot is cropped I was barely able to make out from breadcrumbs that it is in the correct folder - did you also try invoking it?

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0b

## Task 9 - Stored configuration
- Awarded: 0b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 0b
