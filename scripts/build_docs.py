#!/usr/bin/env python3
"""Orchestrate the Zensical docs build with pre- and post-build validation.

Single entrypoint for `just build` and CI. Runs five stages in sequence:

  1. ``scripts/generate_release_notes_table.py`` — regenerate the
     gitignored release-notes table snippet.
  2. ``scripts/generate_cli_snippets.py`` — regenerate the gitignored
     per-command and global-options snippets from
     ``data/vipm-public-cli.json``.
  3. ``scripts/validate_docs_build.py`` — check that the generator's
     outputs are present and shaped as expected.
  4. ``zensical build`` — render the site to ``site/``.
  5. Post-build checks against rendered HTML — guard against regressions
     introduced by the MkDocs→Zensical migration (see
     ``dev-docs/zensical-migration.md``): the release-notes index page
     actually contains the generated table, and the `/report-a-problem/`
     page still emits the meta-refresh redirect that the removed
     `mkdocs-redirects` plugin used to provide. Each check lives in its
     own ``scripts/validators/post_*.py`` module.

Any stage failing exits non-zero so the CI log points at the regression
source. The mike-deploy workflow in ``.github/workflows/ci.yml`` does
NOT call this script; mike invokes `zensical build` itself as a
subprocess, so that workflow keeps its discrete generate + validate-pre
steps.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from validators import (
    post_cli_exit_code_names,
    post_release_notes_table,
    post_report_a_problem_redirect,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"

POST_BUILD_CHECKS = [
    post_release_notes_table.check,
    post_report_a_problem_redirect.check,
    post_cli_exit_code_names.check,
]


def _run(argv: list[str]) -> None:
    print(f"→ {' '.join(argv)}", file=sys.stderr)
    subprocess.run(argv, check=True)


def _run_zensical_build() -> int | None:
    # Build with --clean (clear Zensical's cache) every time. Steps 1-2
    # regenerate the gitignored `_generated/` snippets, but Zensical's
    # incremental cache keys on each page's own source and does NOT track
    # `--8<--` snippet includes as dependencies — so a page like
    # command-reference.md renders from stale cache when only its included
    # snippet changed. A clean build forces a full re-render. (The fast
    # incremental path is `just dev`, which does not use this orchestrator.)
    #
    # Use --strict so enabled validation warnings, including broken internal
    # links and anchors, fail CI instead of shipping silently.
    #
    # Zensical 0.0.x exits 0 even when individual pages hit render errors
    # (e.g., a SnippetMissingError skips the page but the CLI succeeds).
    # Capture output and fail explicitly on any `Error:` line.
    argv = ["zensical", "build", "--clean", "--strict"]
    print(f"→ {' '.join(argv)}", file=sys.stderr)
    result = subprocess.run(argv, capture_output=True, text=True)
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    if result.returncode != 0:
        return result.returncode
    if re.search(r"^Error:", result.stdout + result.stderr, re.MULTILINE):
        print(
            "error: zensical logged page render errors. Zensical 0.0.x exits 0 "
            "on per-page errors; see output above for the specific failure.",
            file=sys.stderr,
        )
        return 1
    return None


def main() -> int:
    _run([sys.executable, str(SCRIPTS_DIR / "generate_release_notes_table.py")])
    _run([sys.executable, str(SCRIPTS_DIR / "generate_cli_snippets.py")])
    _run([sys.executable, str(SCRIPTS_DIR / "validate_docs_build.py")])

    rc = _run_zensical_build()
    if rc is not None:
        return rc

    errors = [msg for check in POST_BUILD_CHECKS if (msg := check()) is not None]
    for msg in errors:
        print(f"error: {msg}", file=sys.stderr)
    if errors:
        return 1
    print(f"ok: built and validated ({len(POST_BUILD_CHECKS)} post-build check(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
