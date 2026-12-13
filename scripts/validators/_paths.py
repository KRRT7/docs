"""Repository paths shared by the check modules."""

from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SNIPPETS_DIR = REPO_ROOT / "docs" / ".snippets"
SITE_DIR = REPO_ROOT / "site"
