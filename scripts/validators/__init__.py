"""Build-time checks for the docs pipeline, one module per check.

Each module exposes a ``check() -> str | None`` function that returns an
error message on failure and ``None`` on success. Modules prefixed
``pre_`` inspect generated snippets before ``zensical build`` runs and
are assembled into ``CHECKS`` by ``scripts/validate_docs_build.py``.
Modules prefixed ``post_`` inspect the rendered ``site/`` and are
assembled into ``POST_BUILD_CHECKS`` by ``scripts/build_docs.py``.

To add a check, create a new module here and append its ``check`` to
the matching list in the orchestrator.
"""
