"""Smoke tests: the package imports and its version metadata is consistent."""

import re
from importlib.metadata import version

import acme_notes

SEMVER = re.compile(r"^\d+\.\d+\.\d+$")


def test_version_is_semver() -> None:
    assert SEMVER.match(acme_notes.__version__)


def test_installed_metadata_matches_package_version() -> None:
    assert version("acme-notes") == acme_notes.__version__
