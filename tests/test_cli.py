import pytest

from sphinxlint.cli import parse_args


@pytest.mark.parametrize(
    ("option", "value", "expected"),
    [
        ("--sort-by", "line,unknown", "filename,line,error_type"),
        ("--jobs", "many", "an integer or 'auto'"),
    ],
)
def test_invalid_option_value(option, value, expected, capsys):
    with pytest.raises(SystemExit) as exc:
        parse_args(["sphinx-lint", option, value])

    assert exc.value.code == 2
    error = capsys.readouterr().err
    assert option in error
    assert expected in error
