# Brightway2 Control Patterns

## Version Baseline

Brightway2 `2.4.7` is an older Python stack that exposes its control surface through `brightway2`, `bw2data`, `bw2calc`, and `bw2io`. The local environment created for this skill is:

```text
envs/brightway2/Scripts/python.exe
Python 3.11.15
brightway2 2.4.7
bw2data 3.6.6
bw2calc 1.8.2
bw2io 0.8.12
```

Treat this as a working local baseline, not a universal compatibility claim.

## Minimal Script Skeleton

```python
from pathlib import Path
from datetime import datetime, timezone
import json

from brightway2 import Database, LCA, methods, projects
import brightway2
import bw2data
import bw2calc
import bw2io

project = "example_project"
projects.set_current(project)

activity = Database("example_database").random()
method = list(methods)[0]

lca = LCA({activity: 1}, method)
lca.lci()
lca.lcia()

result = {
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "project": project,
    "activity": repr(activity.key),
    "method": method,
    "score": float(lca.score),
    "versions": {
        "brightway2": str(brightway2.__version__),
        "bw2data": str(getattr(bw2data, "__version__", "unknown")),
        "bw2calc": str(getattr(bw2calc, "__version__", "unknown")),
        "bw2io": str(getattr(bw2io, "__version__", "unknown")),
    },
}

Path("outputs").mkdir(exist_ok=True)
Path("outputs/lcia_result.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
```

## Import Pattern

Use importer objects instead of ad hoc parsing where possible.

```python
import bw2io as bi
from brightway2 import projects

projects.set_current("import_project")

imp = bi.ExcelImporter("input.xlsx")
imp.apply_strategies()
imp.match_database("ecoinvent")
stats = imp.statistics()

if getattr(imp, "unlinked", None):
    imp.write_excel("outputs/unlinked_exchanges.xlsx")
    raise SystemExit("Unlinked exchanges remain; review outputs/unlinked_exchanges.xlsx")

imp.write_database()
```

## Project Hygiene

- Use a task-specific project name for each repeatable workflow.
- Keep `default` for smoke tests only.
- Before destructive operations, list existing projects and databases.
- Export or write outputs before changing import strategies.

## Evidence Checklist

For every reproducible calculation, capture:

- script path and git commit if available
- environment path and package versions
- input file hashes for user-provided files
- Brightway project name
- database names and activity keys
- method key
- functional unit
- raw LCIA score
- import warnings and unresolved exchanges
