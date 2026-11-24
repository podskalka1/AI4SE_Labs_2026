# Assessment by mimo-2.6-flash

# Week 03 Prompting
- Awarded: 1.5b out of 5b
- Commentary: Task 1 is complete and well documented (three framework-based prompts plus a sourced rationale report), and Task 2 delivers all three prediction sets, per-framework metadata with inference times, and a comparative report. However, Task 2 lacks the explicitly required visualization, and Tasks 3 and 4 contain no student work at all beyond the unmodified assignment texts, so no metric proposal/implementation (Task 3) or statistical/interpretive analysis (Task 4) was submitted.

## Task 1
- Awarded: 1b   (max 1b)
- Commentary: Three non-ROSES, non-zero-shot frameworks (ICIO, SCOPE, Tree of Thoughts) were chosen from https://frompting.com/frameworks, each with a dedicated prompt file (`prompts/ICIO.md`, `prompts/SCOPE.md`, `prompts/ToT.md`) tailored to the Task 2 SQL-retrieval problem, plus `Task_1_report.md` explaining selection rationale, expectations, and exact sources (library section and paper citation, with access date). Both required outputs are present and the prompts were in fact used in Task 2 (matching icio/scope/tot prediction files). Minor caveat: the SCOPE prompt deviates slightly from the framework acronym — its sections are Situation/Context/Objective/Parameters/Evaluation, with no explicit "Plan" stage, and the ICIO "Output" section specifies file deliverables rather than answer structure — but overall the task is successfully completed.

## Task 2
- Awarded: 0.5b   (max 1b)
- Commentary: Delivered: three prediction CSVs of 155 rows each (`icio/scope/tot_predictions.csv`), metadata JSONs recording framework, model, question count, monotonic-clock inference time (53.9 s / 68.5 s / 79.6 s) and errors, and a report with an accuracy/timing table (all three 43/155 = 27.74%) and a reasoned conclusion noting the shared failure mode (returning names without the restaurant IDs the evaluator expects — consistent with the `[id, name]` reference format) and the timing caveat. The "start a new session per prompt" hint is followed (separate GPT-6 sessions). However, the explicitly required "nice visualisation" is entirely absent (markdown table only, no chart/figure anywhere in the submission), no stored evaluator output substantiates the reported figures, and the comparison/error analysis is thin — hence partial credit.

## Task 3
- Awarded: 0b   (max 1b)
- Commentary: No deliverable was submitted. The only file present (`Assignments/Task_3/Task_3.md`) is the unmodified assignment specification; there is no proposed/defended metric, no metric implementation source code, no computed metric values over the Task 2 predictions, and no comparison report (nor the alternative implementation guide).

## Task 4
- Awarded: 0b   (max 2b)
- Commentary: No deliverable was submitted. The only file present (`Assignments/Task_4/Task_4.md`) is the unmodified assignment specification; the required detailed report with tables/graphs of metric values, statistical-significance testing between prompts, and interpretation considering prompt, model, and coding-agent as factors is entirely missing.