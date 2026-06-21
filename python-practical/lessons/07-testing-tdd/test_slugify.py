from __future__ import annotations

from slugify import slugify


def test_slugify_trims_whitespace() -> None:
    assert slugify("  Hello World  ") == "hello-world"


def test_slugify_handles_multiple_spaces() -> None:
    assert slugify("Python  Course") == "python--course"
