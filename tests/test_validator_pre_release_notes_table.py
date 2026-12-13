"""Tests for ``validators.pre_release_notes_table``.

Pre-build check for the release-notes table snippet. Each test uses synthetic
inputs so it is independent of what the live generator produces today.
"""

from __future__ import annotations

from validators import pre_release_notes_table


def test_pre_build_missing_snippet(tmp_path, monkeypatch):
    monkeypatch.setattr(pre_release_notes_table, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(
        pre_release_notes_table, "RELEASE_NOTES_TABLE", tmp_path / "absent.md"
    )

    result = pre_release_notes_table.check()

    assert result is not None
    assert "missing:" in result
    assert "absent.md" in result


def test_pre_build_empty_snippet(tmp_path, monkeypatch):
    snippet = tmp_path / "release-notes-table.md"
    snippet.write_text("| Release | Summary |\n| --- | --- |\n")
    monkeypatch.setattr(pre_release_notes_table, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(pre_release_notes_table, "RELEASE_NOTES_TABLE", snippet)

    result = pre_release_notes_table.check()

    assert result is not None
    assert "empty:" in result


def test_pre_build_snippet_with_rows_ok(tmp_path, monkeypatch):
    snippet = tmp_path / "release-notes-table.md"
    snippet.write_text(
        "| Release | Summary |\n| --- | --- |\n"
        '| <a href="../release-notes/2026.3/">x</a> | bar |\n'
    )
    monkeypatch.setattr(pre_release_notes_table, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(pre_release_notes_table, "RELEASE_NOTES_TABLE", snippet)

    assert pre_release_notes_table.check() is None
