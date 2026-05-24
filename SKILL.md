---
name: ai-brightway2-skill
description: Control Brightway2 life-cycle assessment workflows with AI-assisted, script-first automation. Use when Codex needs to install, verify, operate, debug, or document Brightway2/Brightway 2.5 related Python workflows, including project setup, database import, LCIA calculations, batch runs, reproducibility evidence, GitHub or official documentation checks, and safe handoff packages.
---

# AI Brightway2 Skill

## Core Stance

Treat Brightway2 as a programmable Python LCA engine. Prefer direct Python API control through `brightway2`, `bw2data`, `bw2calc`, and `bw2io`; use GUI automation only when the user explicitly asks for Activity Browser interaction.

Combine network-aware AI control with local reproducibility:

- Verify current package behavior against official docs, GitHub repositories, PyPI, or conda-forge when versions or install rules matter.
- Convert findings into small scripts that can be rerun, logged, and reviewed.
- Keep user data and downloaded proprietary LCI databases under user-approved paths.
- Record enough evidence for another agent to reproduce the calculation.

## Environment Selection

1. Inspect existing environments before installing anything:
   - Check `envs/brightway2/Scripts/python.exe` in the skill directory.
   - Check `python --version`, `py -0p`, `conda --version`, `mamba --version`, `docker --version`, and `wsl --status` as relevant.
2. Do not install Brightway2 into Codex, Hermes, system Python, or Python 3.14.
3. Prefer the local venv if present:
   - `envs/brightway2/Scripts/python.exe`
   - Known working baseline: Python 3.11 with `brightway2==2.4.7`, `bw2data==3.6.6`, `bw2calc==1.8.2`, `bw2io==0.8.12`.
4. If the local venv is missing, create a dedicated project-local environment instead of modifying global Python.
5. If Docker is available and the user wants containerized runs, use Docker for isolation, but still keep scripts and mounted input/output paths explicit.

## Quick Validation

Run the bundled smoke test before doing real work:

```powershell
python scripts/brightway2_smoke.py
```

or, from another Python:

```powershell
envs\brightway2\Scripts\python.exe scripts\brightway2_smoke.py
```

The smoke test must not run `bw2setup()`, import ecoinvent, or mutate a project. It only verifies importability and reports versions.

## Script-First Workflow

For non-trivial work, create or update a script instead of relying on an interactive notebook transcript.

1. Identify the target project name, database names, method keys, input files, and output folder.
2. Explicitly call `projects.set_current(project_name)` before reading or writing Brightway data.
3. For first-time projects, ask before running `bw2setup()` because it writes the `biosphere3` database and default LCIA methods.
4. For imports, prefer `bw2io` importer classes and write an audit summary:
   - source file or folder
   - importer class
   - strategies applied
   - unresolved exchanges
   - database name written
5. For calculations, save a machine-readable output such as JSON or CSV with:
   - Brightway package versions
   - project name
   - database and activity identifiers
   - method key
   - functional unit
   - LCIA score
   - timestamp and script path
6. Keep generated outputs out of the skill root. Use an existing output/evidence folder if one exists; otherwise create a clearly named `outputs/` or `evidence/` folder.

## Brightway2 Control Patterns

Use these API patterns as the default control surface:

```python
from brightway2 import *

projects.set_current("my_project")
# bw2setup()  # only after user approval for first-time setup

db = Database("some_database")
activity = db.random()
method = list(methods)[0]

lca = LCA({activity: 1}, method)
lca.lci()
lca.lcia()
print(lca.score)
```

For Excel imports:

```python
import bw2io as bi

imp = bi.ExcelImporter("input.xlsx")
imp.apply_strategies()
imp.match_database("ecoinvent")
imp.write_database()
```

For deeper import and calculation patterns, read `references/control-patterns.md`.

## Network-Aware Checks

Use web or GitHub checks when:

- The user asks for the latest Brightway, Docker, WSL, Python, PyPI, conda, or Activity Browser guidance.
- Installation fails or dependency constraints look stale.
- You need official examples for an importer, method, or project migration.
- You need to compare Brightway2 and Brightway25 behavior.

Prefer primary sources:

- `brightway-lca/brightway2`
- `brightway-lca/brightway2-data`
- `brightway-lca/brightway2-calc`
- `brightway-lca/brightway2-io`
- `brightway-lca/brightway-documentation`
- `brightway-lca/brightway-examples`
- `LCA-ActivityBrowser/activity-browser` for GUI-related behavior

Summarize source-derived conclusions with links when answering the user.

## Safety Rules

- Never invent ecoinvent credentials, database licenses, impact method names, or activity identifiers.
- Never silently use the `default` Brightway project for a deliverable calculation.
- Never overwrite an existing Brightway project, database, or output without checking intent.
- Do not move or restructure external LCI databases, ecoinvent downloads, vendor files, or user-provided archives.
- Do not claim LCIA results are verified unless the exact script ran successfully in the target environment.
- If an import has unresolved exchanges, stop and report them unless the user explicitly accepts a partial import.

## Handoff

End each substantial task with:

- environment path and Python executable used
- exact command(s) run
- package versions
- project/database/method identifiers touched
- output file paths
- unresolved assumptions or failed checks
