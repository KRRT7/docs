#!/usr/bin/env python3
"""Validate prebuild outputs before `zensical build` runs.

Runs after `scripts/generate_release_notes_table.py` in CI workflows
(`.github/workflows/ci.yml`, `preview.yml`) to catch regressions the
generator's internal checks don't surface:

  1. Generated snippet files exist where `pymdownx.snippets` expects
     them (stronger than `check_paths: true`'s file-exists test, since
     we also verify content shape).
  2. Each generated snippet has the expected shape - for the release-
     notes table, at least one data row; for the CLI exit-codes table,
     named exit-code rows. Catches output-format drift if a generator
     is refactored.

All checks run; every failure is reported in one CI log so authors see
the full picture. Each check lives in its own ``scripts/validators/pre_*.py``
module; add a module and extend ``CHECKS`` when new prebuild artifacts land.
"""

from __future__ import annotations

import sys

from validators import pre_exit_codes_table, pre_release_notes_table

CHECKS = [pre_release_notes_table.check, pre_exit_codes_table.check]


def main() -> int:
    errors = [msg for check in CHECKS if (msg := check()) is not None]
    for msg in errors:
        print(f"error: {msg}", file=sys.stderr)
    if errors:
        return 1
    print(f"ok: validated {len(CHECKS)} check(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
