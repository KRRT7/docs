"""Post-build: the command reference renders named CLI exit codes."""

from __future__ import annotations

from validators._paths import REPO_ROOT, SITE_DIR

COMMAND_REFERENCE_INDEX = SITE_DIR / "cli" / "command-reference" / "index.html"


def check() -> str | None:
    if not COMMAND_REFERENCE_INDEX.is_file():
        return (
            f"missing rendered page: {COMMAND_REFERENCE_INDEX.relative_to(REPO_ROOT)}"
        )
    html = COMMAND_REFERENCE_INDEX.read_text()
    markers = [
        "<th>Exit Code</th>",
        "<code>SUCCESS</code>",
        "<code>USER_INTERRUPTED</code>",
    ]
    missing = [marker for marker in markers if marker not in html]
    if missing:
        return (
            f"{COMMAND_REFERENCE_INDEX.relative_to(REPO_ROOT)} is missing rendered "
            f"CLI exit-code name marker(s): {', '.join(missing)}. Check the "
            f"`_generated/exit-codes.md` snippet include in "
            f"docs/cli/command-reference.md."
        )
    return None
