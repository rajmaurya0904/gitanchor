"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import gitanchor


def test_version_is_set() -> None:
    assert gitanchor.__version__
