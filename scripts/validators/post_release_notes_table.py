"""Post-build: the release-notes index renders the table with valid links."""

from __future__ import annotations

import re

from validators._paths import REPO_ROOT, SITE_DIR

RELEASE_NOTES_INDEX = SITE_DIR / "release-notes" / "index.html"


def check() -> str | None:
    if not RELEASE_NOTES_INDEX.is_file():
        return f"missing rendered page: {RELEASE_NOTES_INDEX.relative_to(REPO_ROOT)}"
    html = RELEASE_NOTES_INDEX.read_text()
    if "<table>" not in html:
        return (
            f"{RELEASE_NOTES_INDEX.relative_to(REPO_ROOT)} has no <table> — "
            f"the release-notes snippet did not render. Check the "
            f"pymdownx.snippets include in docs/release-notes/index.md."
        )
    # Confirm at least one row links back into a release subpage in the
    # expected `../release-notes/<slug>/` form. This specific pattern
    # resolves to `/release-notes/<slug>/` from the un-versioned index
    # page and to `/<version>/release-notes/<slug>/` from a mike-versioned
    # one. A bare `<slug>/` href (what the generator emits literally) gets
    # rewritten by Zensical to `../<slug>/`, which routes to `/<slug>/`
    # (top-level, 404), so we reject any non-`../release-notes/` form.
    if not re.search(r'<a href="\.\./release-notes/[^/"]+/"', html):
        return (
            f"{RELEASE_NOTES_INDEX.relative_to(REPO_ROOT)} table has no row "
            f"links in the expected `../release-notes/<slug>/` form — the "
            f"generated snippet may be header-only, or Zensical's URL "
            f"rewriting changed and the links now 404."
        )
    return None
