"""Minimal Brightway2 environment smoke test.

This script verifies imports and versions only. It intentionally avoids
`bw2setup()` and any Brightway project/database mutation.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    import brightway2
    import bw2calc
    import bw2data
    import bw2io
    from brightway2 import Database, LCA, bw2setup, projects

    result = {
        "python": sys.version.split()[0],
        "executable": sys.executable,
        "brightway2": str(getattr(brightway2, "__version__", "unknown")),
        "bw2data": str(getattr(bw2data, "__version__", "unknown")),
        "bw2calc": str(getattr(bw2calc, "__version__", "unknown")),
        "bw2io": str(getattr(bw2io, "__version__", "unknown")),
        "current_project": str(projects.current),
        "core_imports_ok": all(obj is not None for obj in (Database, LCA, bw2setup)),
        "script": str(Path(__file__).resolve()),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["core_imports_ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
