"""Tests of the metadata that the container image carries."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def test_source_label_names_the_repository_that_the_readme_clones() -> None:
    dockerfile = ROOT / "Dockerfile"
    if not dockerfile.is_file():
        pytest.skip("the development container and the mutation copy hold no Dockerfile")
    readme = ROOT / "README.md"
    label = re.search(r'image\.source="([^"]+)"', dockerfile.read_text(encoding="utf-8"))
    clone = re.search(r"git clone (\S+)\.git", readme.read_text(encoding="utf-8"))
    assert label is not None
    assert clone is not None
    assert label[1] == clone[1]
