# Sphinx Lint

[![PyPI](https://img.shields.io/pypi/v/sphinx-lint)
 ![Monthly downloads](https://img.shields.io/pypi/dm/sphinx-lint)
 ![Supported Python Version](https://img.shields.io/pypi/pyversions/sphinx-lint.svg)
](https://pypi.org/project/sphinx-lint)
[![GitHub Workflow Status](https://img.shields.io/github/actions/workflow/status/sphinx-contrib/sphinx-lint/tests.yml?branch=main)](https://github.com/sphinx-contrib/sphinx-lint/actions)

Sphinx Lint is based on [rstlint.py from
CPython](https://github.com/python/cpython/blob/e0433c1e7/Doc/tools/rstlint.py).


## What is Sphinx Lint, what is it not?

Sphinx Lint should:

- be reasonably fast so it's comfortable to use as a linter in your editor.
- be usable on a single file.
- not give any false positives (probably a utopia, but let's try).
- not spend too much effort finding errors that sphinx-build already finds (or can easily find).
- focus on finding errors that are **not** visible to sphinx-build.


## Using Sphinx Lint

Here are some example invocations of Sphinx Lint from the command line:

```sh
sphinx-lint           # check all dirs and files
sphinx-lint file.rst  # check a single file
sphinx-lint docs      # check a directory
sphinx-lint -i venv   # ignore a file/directory
sphinx-lint -h        # for more options
```

To ignore multiple paths, separate them with commas or repeat `--ignore`:

```sh
sphinx-lint --ignore _build,venv docs
sphinx-lint --ignore _build --ignore venv docs
```

Each comma separates two entries, so a path containing a literal comma
cannot be passed as a single ignore pattern.

Sphinx Lint can also be used via [pre-commit](https://pre-commit.com).
We recommend using a configuration like this:

```yaml
  - repo: https://github.com/sphinx-contrib/sphinx-lint
    rev: LATEST_SPHINXLINT_RELEASE_TAG
    hooks:
      - id: sphinx-lint
```


### Selecting checks

Most checks are enabled by default. The following checks are available but disabled by default:

| Check | Description |
| --- | --- |
| `default-role` | Reports default roles, such as `` `print` ``, which many projects allow. |
| `leaked-markup` | Checks built HTML files for leaked reStructuredText markup. |
| `line-too-long` | Reports lines longer than 80 characters by default; use `--max-line-length` to change the limit. |
| `triple-backticks` | Reports triple backticks, such as `` ```text``` ``, which are valid but uncommon reStructuredText. |

Use `--enable` to opt into one or more checks:

```sh
sphinx-lint --enable=default-role docs
sphinx-lint --enable=default-role,line-too-long docs
sphinx-lint --enable=all docs
```

In a pre-commit configuration, pass the option using `args`:

```yaml
  - repo: https://github.com/sphinx-contrib/sphinx-lint
    rev: LATEST_SPHINXLINT_RELEASE_TAG
    hooks:
      - id: sphinx-lint
        args: [--enable=default-role]
```

Run `sphinx-lint --list` to see every available check and whether it is enabled. You can combine `--list` with `--enable` and `--disable` to preview the resulting selection.


## Known issues

Currently Sphinx Lint can't work with tables, there's no understanding
of how `linesplit` works in tables, like:

```rst
   +-----------------------------------------+-----------------------------+---------------+
   | Method                                  | Checks that                 | New in        |
   +=========================================+=============================+===============+
   | :meth:`assertEqual(a, b)                | ``a == b``                  |               |
   | <TestCase.assertEqual>`                 |                             |               |
   +-----------------------------------------+-----------------------------+---------------+
```

as Sphinx Lint works line by line it will inevitably think the `:meth:` role is not closed properly.

To avoid false positives, some rules are skipped if we're in a table.


## Contributing

### Running the tests

From the repository root, run the test suite with [tox](https://tox.wiki/en/stable/installation.html).
Tox creates a virtual environment and installs Sphinx Lint with its test dependencies:

```sh
tox -e py
```

To run one test function, pass its pytest node ID after `--`. For example, this
runs the checks for fixtures that should produce diagnostics:

```sh
tox -e py -- tests/test_sphinxlint.py::test_sphinxlint_shall_not_pass
```

### Adding a checker fixture

Put a small example in `tests/fixtures/xpass/` if all checkers should accept it,
or in `tests/fixtures/xfail/` if a checker should flag it. The tests pick up
new files in both directories automatically and enable all checkers.

For an `xfail` fixture, include one `.. expect: ` comment per expected diagnostic.
For example, run the checker against the dangling-hyphen fixture:

```sh
tox exec -e py -- sphinx-lint --enable all tests/fixtures/xfail/dangling-hyphen.rst
```

Compare the output with the comment in that fixture:

```rst
.. expect: Line ends with dangling hyphen (dangling-hyphen)
```

After the local tests pass, you can check for false positives in other projects'
documentation. Run `sh download-more-tests.sh` to fetch the optional fixtures,
then `tox -e py -- tests/test_xpass_friends.py` to lint them.

### Checking reStructuredText syntax

A quick way to test if some syntax is valid from a pure
reStructuredText point of view, one case use `docutils`'s `pseudoxml`
writer, like:

```text
$ docutils --writer=pseudoxml tests/fixtures/xpass/role-in-code-sample.rst
<document source="tests/fixtures/xpass/role-in-code-sample.rst">
    <paragraph>
        Found in the pandas documentation, this is valid:
    <bullet_list bullet="*">
        <list_item>
            <paragraph>
                A pandas class (in the form
                <literal>
                    :class:`pandas.Series`
                )
        <list_item>
            <paragraph>
                A pandas method (in the form
                <literal>
                    :meth:`pandas.Series.sum`
                )
        <list_item>
            <paragraph>
                A pandas function (in the form
                <literal>
                    :func:`pandas.to_datetime`
                )
    <paragraph>
        it's documenting roles using code samples (double backticks).
```


## Releasing

1. Make sure that the [CI tests pass](https://github.com/sphinx-contrib/sphinx-lint/actions)
   and optionally double-check locally with "friends projects" by running:

       sh download-more-tests.sh
       python -m pytest
2. Go on the [Releases page](https://github.com/sphinx-contrib/sphinx-lint/releases)
3. Click "Draft a new release"
4. Click "Choose a tag"
5. Type the next vX.Y.Z version and select "Create new tag: vX.Y.Z on publish"
6. Leave the "Release title" blank (it will be autofilled)
7. Click "Generate release notes" and amend as required
8. Click "Publish release"
9. Check the tagged
   [GitHub Actions build](https://github.com/sphinx-contrib/sphinx-lint/actions/workflows/deploy.yml)
   has [deployed to PyPI](https://pypi.org/project/sphinx-lint/#history)


## License

As this script was in the CPython repository the license is the Python
Software Foundation Licence Version 2, see the LICENSE file for a full
version.
