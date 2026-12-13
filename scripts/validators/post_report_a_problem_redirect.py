"""Post-build: `/report-a-problem/` still redirects to `../support/`."""

from __future__ import annotations

from validators._paths import REPO_ROOT, SITE_DIR

REPORT_A_PROBLEM_INDEX = SITE_DIR / "report-a-problem" / "index.html"


def check() -> str | None:
    if not REPORT_A_PROBLEM_INDEX.is_file():
        return f"missing rendered page: {REPORT_A_PROBLEM_INDEX.relative_to(REPO_ROOT)}"
    html = REPORT_A_PROBLEM_INDEX.read_text()
    # Require the full `url=../support/` form. A bare `url=support/`
    # resolves from `/report-a-problem/` to `/report-a-problem/support/`
    # (404); raw HTML meta tags aren't URL-rewritten by Zensical the way
    # markdown links are, so the source has to spell the correct relative
    # path explicitly. See P2 in the PR review history.
    if 'http-equiv="refresh"' not in html or "url=../support/" not in html:
        return (
            f"{REPORT_A_PROBLEM_INDEX.relative_to(REPO_ROOT)} is missing the "
            f"meta-refresh redirect to `../support/`. This was previously "
            f"provided by the removed mkdocs-redirects plugin; it is now "
            f"inline in docs/report-a-problem.md."
        )
    return None
