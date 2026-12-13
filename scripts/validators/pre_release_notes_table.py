"""Pre-build: the release-notes table snippet exists and has data rows."""

from __future__ import annotations

import re

from validators._paths import REPO_ROOT, SNIPPETS_DIR

RELEASE_NOTES_TABLE = SNIPPETS_DIR / "release-notes-table.md"
RELEASE_NOTES_ROW_RE = re.compile(r"^\| <a href", re.MULTILINE)


def check() -> str | None:
    rel = RELEASE_NOTES_TABLE.relative_to(REPO_ROOT)
    if not RELEASE_NOTES_TABLE.is_file():
        return (
            f"missing: {rel} — run `scripts/generate_release_notes_table.py` "
            f"(or `just prebuild`) before building."
        )
    content = RELEASE_NOTES_TABLE.read_text()
    if not RELEASE_NOTES_ROW_RE.search(content):
        return (
            f"empty: {rel} has no data rows (no lines matching `^| <a href`). "
            f"The generator may have found no `docs/release-notes/*.md` files, "
            f"or the output format has drifted."
        )
    return None
