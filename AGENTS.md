# Repository Guidelines

## Project Structure & Module Organization

This repository contains AI for Software Engineering labs organized by week:

- `Week_03_Prompting/`: assignment prompts, datasets, predictions, and reports.
- `Week_04_Requirements/Task_1/`: the Python `requirements-refiner` package. Implementation lives in `src/requirements_refiner/`, tests in `tests/`, and design/report documentation in `docs/`. Input corpora belong in `data/corpus/`; generated requirements belong in `output/`.
- `Week_05_Designing/Tasks/`: design exercises, source materials, ADRs, and conversation notes.
- `Week_06_Implementation/`: repository chunking, embedding, and retrieval scripts, plus assignment reports.
- `Week_08_Dissecting/Assignments/`: dissection exercises and task deliverables.
- `Assessments/`: lecturer and model assessments.

Keep each deliverable with its corresponding week and task; follow existing `Task_*.md` and report naming patterns.

## Build, Test, and Development Commands

There is no repository-wide build. For the requirements refiner, run these PowerShell commands from `Week_04_Requirements/Task_1/` using Python 3.11+:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[test]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m requirements_refiner.loader_smoke data/corpus
```

These create an environment, install the package and test dependencies, run offline tests, and validate corpus loading without an LLM. For live execution, configure `.env` and follow the package README. Week 06 scripts expose options through `python <script_name>.py --help`.

## Coding Style & Naming Conventions

Use four-space Python indentation, `snake_case` functions/modules, `PascalCase` classes, and `UPPER_CASE` constants. Match surrounding code; use type annotations and explicit validation in the requirements package. Keep Markdown headings descriptive and paths relative where practical. No formatter or linter is configured in `pyproject.toml`.

## Testing Guidelines

Use pytest with `test_*.py` files and `test_*` functions. Add regression tests for changed behavior, using mocked LLM clients and temporary directories. Default tests must remain offline and credential-free. No coverage threshold is configured.

## Commit & Pull Request Guidelines

History uses short week/task descriptions, such as `Week 06 Add explicit model constraints`. Follow that pattern with a clear action. PRs should identify the affected assignment, explain changes, list validation commands/results, and link relevant tasks or issues. Include screenshots when changing visual deliverables.

## Security & Configuration

Copy `.env.example` to `.env` for local configuration. Never commit credentials, virtual environments, or raw API caches. Review generated artifacts before committing; keep intended reports and final outputs with their assignments.
