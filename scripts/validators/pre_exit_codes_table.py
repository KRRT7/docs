"""Pre-build: the CLI exit-codes snippet exists and has named rows."""

from __future__ import annotations

import re

from validators._paths import REPO_ROOT, SNIPPETS_DIR

EXIT_CODES_TABLE = SNIPPETS_DIR / "_generated" / "exit-codes.md"
EXIT_CODES_HEADER_RE = re.compile(r"^\| Exit Code \| Meaning \|$", re.MULTILINE)
EXIT_CODE_NAME_ROW_RE = re.compile(r"^\| `\d+` `[A-Z0-9_]+` \|", re.MULTILINE)


def check() -> str | None:
    rel = EXIT_CODES_TABLE.relative_to(REPO_ROOT)
    if not EXIT_CODES_TABLE.is_file():
        return (
            f"missing: {rel} - run `scripts/generate_cli_snippets.py` "
            f"(or `just prebuild`) before building."
        )
    content = EXIT_CODES_TABLE.read_text()
    if not EXIT_CODES_HEADER_RE.search(content):
        return f"malformed: {rel} is missing the `Exit Code | Meaning` header."
    if not EXIT_CODE_NAME_ROW_RE.search(content):
        return (
            f"empty: {rel} has no named exit-code rows. The CLI JSON may be "
            f"missing `exit_codes[].name`, or the output format has drifted."
        )
    return None
