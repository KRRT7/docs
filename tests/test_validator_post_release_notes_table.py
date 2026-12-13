"""Tests for ``validators.post_release_notes_table``.

Post-build check for the rendered release-notes table. Each test uses synthetic
inputs so it is independent of what the live generator produces today.
"""

from __future__ import annotations

from pathlib import Path

from validators import post_release_notes_table


def _write_html(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body)


def _point_release_notes_at(monkeypatch, tmp_path: Path, html_path: Path) -> None:
    monkeypatch.setattr(post_release_notes_table, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(post_release_notes_table, "RELEASE_NOTES_INDEX", html_path)


def test_post_release_notes_missing_file(tmp_path, monkeypatch):
    html_path = tmp_path / "site" / "release-notes" / "index.html"
    _point_release_notes_at(monkeypatch, tmp_path, html_path)

    result = post_release_notes_table.check()

    assert result is not None
    assert "missing rendered page" in result


def test_post_release_notes_no_table_tag(tmp_path, monkeypatch):
    html_path = tmp_path / "site" / "release-notes" / "index.html"
    _write_html(html_path, "<html><body><h1>Release Notes</h1></body></html>")
    _point_release_notes_at(monkeypatch, tmp_path, html_path)

    result = post_release_notes_table.check()

    assert result is not None
    assert "no <table>" in result


def test_post_release_notes_wrong_href_form_fails(tmp_path, monkeypatch):
    # Regression guard for PR #77 P1: a stray `../<slug>/` (no
    # `release-notes/` segment) would render broken links.
    html_path = tmp_path / "site" / "release-notes" / "index.html"
    _write_html(
        html_path,
        '<table><tr><td><a href="../2026.3/">x</a></td></tr></table>',
    )
    _point_release_notes_at(monkeypatch, tmp_path, html_path)

    result = post_release_notes_table.check()

    assert result is not None
    assert "expected `../release-notes/<slug>/` form" in result


def test_post_release_notes_correct_form_ok(tmp_path, monkeypatch):
    html_path = tmp_path / "site" / "release-notes" / "index.html"
    _write_html(
        html_path,
        '<table><tr><td><a href="../release-notes/2026.3/">x</a></td></tr></table>',
    )
    _point_release_notes_at(monkeypatch, tmp_path, html_path)

    assert post_release_notes_table.check() is None
