"""Tests for the ``--ignore`` option."""

import pytest

from sphinxlint.cli import main

FIXTURE = "trailing whitespace here \n"


@pytest.fixture
def tree(tmp_path):
    """Build a tree with two ignorable subdirs, each holding a faulty file."""
    for name in ("ignored_dir1", "ignored_dir2"):
        sub = tmp_path / name
        sub.mkdir()
        (sub / "faulty.rst").write_text(FIXTURE, encoding="UTF-8")
    return tmp_path


@pytest.mark.parametrize(
    ("options", "expected_dirs"),
    [
        (["-i", "ignored_dir1,ignored_dir2"], []),
        (["-i", "ignored_dir1", "-i", "ignored_dir2"], []),
        (["--ignore", "ignored_dir1"], ["ignored_dir2"]),
        (["-i", ""], ["ignored_dir1", "ignored_dir2"]),
    ],
    ids=["comma-separated", "repeated", "single", "empty"],
)
def test_ignore(tree, capsys, options, expected_dirs):
    has_errors = main(["sphinxlint.py", *options, str(tree)])
    out, err = capsys.readouterr()
    assert bool(has_errors) == bool(expected_dirs)
    if not expected_dirs:
        assert err == ""
        assert out == "No problems found.\n"
    for name in ("ignored_dir1", "ignored_dir2"):
        assert (name in err) == (name in expected_dirs)
