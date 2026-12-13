"""Tests for ``validators.pre_exit_codes_table``.

Pre-build check for the CLI exit-codes table snippet. Each test uses synthetic
inputs so it is independent of what the live generator produces today.
"""

from __future__ import annotations

from validators import pre_exit_codes_table


def test_pre_build_missing_exit_codes_table(tmp_path, monkeypatch):
    snippet = tmp_path / "missing" / "exit-codes.md"
    monkeypatch.setattr(pre_exit_codes_table, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(pre_exit_codes_table, "EXIT_CODES_TABLE", snippet)

    result = pre_exit_codes_table.check()

    assert result is not None
    assert "missing:" in result
    assert "exit-codes.md" in result


def test_pre_build_exit_codes_table_without_combined_column_fails(
    tmp_path, monkeypatch
):
    snippet = tmp_path / "exit-codes.md"
    snippet.write_text(
        "| Code | Name | Meaning |\n|---|---|---|\n| `0` | `SUCCESS` | Success |\n"
    )
    monkeypatch.setattr(pre_exit_codes_table, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(pre_exit_codes_table, "EXIT_CODES_TABLE", snippet)

    result = pre_exit_codes_table.check()

    assert result is not None
    assert "Exit Code | Meaning" in result


def test_pre_build_exit_codes_table_with_named_rows_ok(tmp_path, monkeypatch):
    snippet = tmp_path / "exit-codes.md"
    snippet.write_text(
        "| Exit Code | Meaning |\n"
        "|---|---|\n"
        "| `0` `SUCCESS` | Operation completed successfully |\n"
    )
    monkeypatch.setattr(pre_exit_codes_table, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(pre_exit_codes_table, "EXIT_CODES_TABLE", snippet)

    assert pre_exit_codes_table.check() is None
