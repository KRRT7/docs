"""Tests for ``validators.post_cli_exit_code_names``.

Post-build check for rendered CLI exit-code names. Each test uses synthetic
inputs so it is independent of what the live generator produces today.
"""

from __future__ import annotations

from pathlib import Path

from validators import post_cli_exit_code_names


def _write_html(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body)


def _point_command_reference_at(monkeypatch, tmp_path: Path, html_path: Path) -> None:
    monkeypatch.setattr(post_cli_exit_code_names, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(post_cli_exit_code_names, "COMMAND_REFERENCE_INDEX", html_path)


def test_post_cli_exit_code_names_missing_file(tmp_path, monkeypatch):
    html_path = tmp_path / "site" / "cli" / "command-reference" / "index.html"
    _point_command_reference_at(monkeypatch, tmp_path, html_path)

    result = post_cli_exit_code_names.check()

    assert result is not None
    assert "missing rendered page" in result


def test_post_cli_exit_code_names_without_exit_code_column_fails(tmp_path, monkeypatch):
    html_path = tmp_path / "site" / "cli" / "command-reference" / "index.html"
    _write_html(
        html_path,
        "<table><tr><th>Code</th><th>Name</th><th>Meaning</th></tr>"
        "<tr><td><code>0</code></td><td>Success</td></tr></table>",
    )
    _point_command_reference_at(monkeypatch, tmp_path, html_path)

    result = post_cli_exit_code_names.check()

    assert result is not None
    assert "<th>Exit Code</th>" in result


def test_post_cli_exit_code_names_rendered_ok(tmp_path, monkeypatch):
    html_path = tmp_path / "site" / "cli" / "command-reference" / "index.html"
    _write_html(
        html_path,
        "<table><tr><th>Exit Code</th><th>Meaning</th></tr>"
        "<tr><td><code>0</code> <code>SUCCESS</code></td><td>Success</td></tr>"
        "<tr><td><code>130</code> <code>USER_INTERRUPTED</code></td>"
        "<td>Interrupted</td></tr></table>",
    )
    _point_command_reference_at(monkeypatch, tmp_path, html_path)

    assert post_cli_exit_code_names.check() is None
