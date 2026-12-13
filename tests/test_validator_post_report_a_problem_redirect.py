"""Tests for ``validators.post_report_a_problem_redirect``.

Post-build check for the `/report-a-problem/` redirect. Each test uses synthetic
inputs so it is independent of what the live generator produces today.
"""

from __future__ import annotations

from pathlib import Path

from validators import post_report_a_problem_redirect


def _write_html(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body)


def _point_report_at(monkeypatch, tmp_path: Path, html_path: Path) -> None:
    monkeypatch.setattr(post_report_a_problem_redirect, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(
        post_report_a_problem_redirect, "REPORT_A_PROBLEM_INDEX", html_path
    )


def test_post_report_a_problem_missing_file(tmp_path, monkeypatch):
    html_path = tmp_path / "site" / "report-a-problem" / "index.html"
    _point_report_at(monkeypatch, tmp_path, html_path)

    result = post_report_a_problem_redirect.check()

    assert result is not None
    assert "missing rendered page" in result


def test_post_report_a_problem_wrong_url_fails(tmp_path, monkeypatch):
    # Regression guard for PR #77 P2: bare `url=support/` would
    # resolve from `/report-a-problem/` to `/report-a-problem/support/`.
    html_path = tmp_path / "site" / "report-a-problem" / "index.html"
    _write_html(html_path, '<meta http-equiv="refresh" content="0; url=support/">')
    _point_report_at(monkeypatch, tmp_path, html_path)

    result = post_report_a_problem_redirect.check()

    assert result is not None
    assert "`../support/`" in result


def test_post_report_a_problem_correct_form_ok(tmp_path, monkeypatch):
    html_path = tmp_path / "site" / "report-a-problem" / "index.html"
    _write_html(html_path, '<meta http-equiv="refresh" content="0; url=../support/">')
    _point_report_at(monkeypatch, tmp_path, html_path)

    assert post_report_a_problem_redirect.check() is None


def test_post_report_a_problem_missing_refresh_fails(tmp_path, monkeypatch):
    html_path = tmp_path / "site" / "report-a-problem" / "index.html"
    _write_html(html_path, "<html><body>no redirect</body></html>")
    _point_report_at(monkeypatch, tmp_path, html_path)

    result = post_report_a_problem_redirect.check()

    assert result is not None
