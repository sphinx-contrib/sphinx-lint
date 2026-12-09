import pytest

from sphinxlint.checkers import check_literal_inside_emphasis
from sphinxlint.cli import main
from sphinxlint.sphinxlint import check_text
from sphinxlint.utils import po2rst


def _lint(text, filename="sample.rst"):
    return [
        (err.line_no, err.msg)
        for err in check_text(filename, text, {check_literal_inside_emphasis})
    ]


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        (
            "Sample\n======\n\n.. note:: **``event_id`` deduplication**\n",
            [(4, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            "*``event_id`` deduplication*\n",
            [(1, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            "**``event_id``**\n",
            [(1, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            "*``event_id``*\n",
            [(1, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            "**prefix ``a`` and ``b`` suffix**\n",
            [
                (1, "inline literal inside emphasis: '``a``'"),
                (1, "inline literal inside emphasis: '``b``'"),
            ],
        ),
        (
            "**``a``/``b``**\n",
            [
                (1, "inline literal inside emphasis: '``a``'"),
                (1, "inline literal inside emphasis: '``b``'"),
            ],
        ),
        (
            "**first line\n``event_id`` second line**\n",
            [(2, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            "*first line\n``event_id`` second line*\n",
            [(2, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            "**first line ``event_id\ncontinuation`` end**\n",
            [(1, "inline literal inside emphasis: '``event_id\\ncontinuation``'")],
        ),
        (
            "foo(**``bar``**, *``baz``*)\n",
            [
                (1, "inline literal inside emphasis: '``bar``'"),
                (1, "inline literal inside emphasis: '``baz``'"),
            ],
        ),
        (
            "**(``event_id``)** and *(``other``)*\n",
            [
                (1, "inline literal inside emphasis: '``event_id``'"),
                (1, "inline literal inside emphasis: '``other``'"),
            ],
        ),
        (
            "***``event_id``***\n",
            [(1, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            "**foo *``event_id``* bar**\n",
            [(1, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            "*foo **``event_id``** bar*\n",
            [(1, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            r"foo\ **``event_id``**\ bar" + "\n",
            [(1, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            r"**``event_id``\ s**" + "\n",
            [(1, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            r"**``code\\``**" + "\n",
            [(1, r"inline literal inside emphasis: '``code\\\\``'")],
        ),
        (
            "**``event_id``**::\n\n   **``inside_literal_block``**\n",
            [(1, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            "Title with **``code``**\n=======================\n",
            [(1, "inline literal inside emphasis: '``code``'")],
        ),
        (
            ":param x: Wrapped **bold\n   with ``foo``** here.\n:returns: *bar*.\n",
            [(2, "inline literal inside emphasis: '``foo``'")],
        ),
        (
            ":param **``x``**: description\n",
            [(1, "inline literal inside emphasis: '``x``'")],
        ),
        (
            ".. |sub| replace:: **``event_id``**\n",
            [(1, "inline literal inside emphasis: '``event_id``'")],
        ),
        (
            "``foo``\\ **``bar``**\n",
            [(1, "inline literal inside emphasis: '``bar``'")],
        ),
        (
            "**``bar``**\\ ``foo``\n",
            [(1, "inline literal inside emphasis: '``bar``'")],
        ),
        (
            "*a* **``b``** and **c** *``d``*\n",
            [
                (1, "inline literal inside emphasis: '``b``'"),
                (1, "inline literal inside emphasis: '``d``'"),
            ],
        ),
        (
            "**```triple```**\n",
            [(1, "inline literal inside emphasis: '```triple```'")],
        ),
    ],
)
def test_literal_inside_emphasis_positive(source, expected):
    assert _lint(source) == expected


@pytest.mark.parametrize(
    "source",
    [
        ".. note:: ``event_id`` deduplication\n",
        "``**bold**`` and ``*italic*``\n",
        "``*a`` and ``b*``\n",
        "``**a`` and ``b**``\n",
        "``(*a)`` and ``code`` and ``(b*)``\n",
        "``foo *bar`` and ``code`` and ``baz* qux``\n",
        "*hello* ``code`` *world*\n",
        "**hello** ``code`` **world**\n",
        "**hello**\\ ``code``\\ **world**\n",
        r"\**``code``\**" + "\n",
        r"\*\*``code``\*\*" + "\n",
        r"\*``code``\*" + "\n",
        r"\**``code``**" + "\n",
        r"\*``code``*" + "\n",
        r"**``code``\**" + "\n",
        r"*``code``\*" + "\n",
        r"**\``code``**" + "\n",
        r"**``code\``**" + "\n",
        r"**`\`code``**" + "\n",
        r"**``code`\`**" + "\n",
        r"*\``code``*" + "\n",
        r"*``code\``*" + "\n",
        r"**``code``\ **" + "\n",
        r"\\**``code``**" + "\n",
        "2 * ``a`` * 3\n",
        "* ``a`` *\n",
        "** ``a`` **\n",
        "a*``foo``*\n",
        "a**``foo``**\n",
        "*``foo``*s\n",
        "**``foo``**s\n",
        'Use "*" and ``foo`` and "*".\n',
        "Use '*' and ``foo`` and '*'.\n",
        "Use (*) and ``foo`` and (*).\n",
        'Use "**" and ``foo`` and "**".\n',
        "[*]_ ``foo`` [*]_.\n",
        '**Enclose in "``" and "``" delimiters.**\n',
        "**use `` and ``**\n",
        "**``**\n",
        "**````**\n",
        "**`single` inside bold**\n",
        ":code:`*``foo``*`\n",
        r":emphasis:`This ``Too Shall\`\` Pass`" + "\n",
        "`*``foo``* <https://example.com>`_\n",
        "Use :math:`a * b` and ``code`` and :math:`c * d`.\n",
        "Use _`a * b` and ``code`` and _`c * d`.\n",
        "Use |a*b| and ``code`` and |c*d|.\n",
        "|*``foo``*|\n",
        "***\n``a``\n***\n",
        "****\n``a``\n****\n",
        "*****\n``a``\n*****\n",
        ":param *args: Uses ``foo``.\n:returns: A *bar* value.\n",
        "* Item with *args and ``foo``.\n* Item with *bar*.\n",
        ".. function:: foo(*args)\n.. note:: Use ``bar`` with *baz*.\n",
        ".. **``event_id``**\n",
        "..\n   **``event_id``**\n",
        ".. comment\n   **``event_id``**\n",
        "Example::\n\n   **``event_id``**\n",
        "::\n\n   **``event_id``**\n",
        ".. code-block:: rst\n\n   **``event_id``**\n",
        ".. code:: rst\n\n   **``event_id``**\n",
        '.. doctest::\n\n   >>> "**``event_id``**"\n',
        ".. raw:: html\n\n   **``event_id``**\n",
        (
            "+------------------+------------------+\n"
            "| *emphasis        | ``literal``      |\n"
            "| across lines*    |                  |\n"
            "+------------------+------------------+\n"
        ),
        r"``foo\`` and *bar* and ``baz`` and *qux*" + "\n",
        "``*args`` and ``**kwargs``\n",
    ],
)
def test_literal_inside_emphasis_negative(source):
    assert _lint(source) == []


def test_literal_inside_emphasis_po():
    po = 'msgid "Use ``event_id``"\nmsgstr "**``event_id``**"\n'
    assert _lint(po2rst(po), filename="sample.po") == [
        (1, "inline literal inside emphasis: '``event_id``'")
    ]


def test_literal_inside_emphasis_cli_disable(tmp_path, capsys):
    sample = tmp_path / "sample.rst"
    sample.write_text(
        "Sample\n======\n\n.. note:: **``event_id`` deduplication**\n",
        encoding="utf-8",
    )
    rc = main(["sphinx-lint", str(sample)])
    out, err = capsys.readouterr()
    assert rc == 1
    assert out == ""
    assert (
        f"{sample}:4: inline literal inside emphasis: '``event_id``' "
        "(literal-inside-emphasis)"
    ) in err

    rc = main(["sphinx-lint", "--disable", "literal-inside-emphasis", str(sample)])
    out, err = capsys.readouterr()
    assert rc == 0
    assert out == "No problems found.\n"
    assert err == ""
