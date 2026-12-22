# Locale Check

[![Tests](https://github.com/volkan-creator/locale-check/actions/workflows/tests.yml/badge.svg)](https://github.com/volkan-creator/locale-check/actions/workflows/tests.yml)

Catch missing keys, blank translations and mismatched placeholders before
shipping JSON translations. Runs offline with Python 3.10+ and no runtime
dependencies.

## Try it

[Explore a broken checkout menu](examples/first-check.ipynb) with saved
results on GitHub, or [run the example in Colab](https://colab.research.google.com/github/volkan-creator/locale-check/blob/main/examples/first-check.ipynb).
Use the local command below for private catalogs.

Download and extract the [source archive](https://github.com/volkan-creator/locale-check/releases/latest).
From that directory, run the intentionally broken sample.

    python locale_check.py examples/en.json examples/broken.json

The cart label lost the item count, and the payment button is blank.

    placeholders "/cart/label" missing=['{0}'] unexpected=[]
    blank "/cart/pay"
    2 finding(s)

Text reports show readable paths such as "/checkout/pay💳" when the output
encoding supports them. Control characters stay escaped so each finding fits
on one line. If a path cannot be encoded, the report uses ASCII escapes for
that path. The JSON report preserves the original key in either case.

Compare the corrected catalog. The result is an empty JSON array.

    python locale_check.py examples/en.json examples/corrected.json --json

## Install the command

In a virtual environment, run the following command from the source directory.

    python -m pip install .
    locale-check examples/en.json examples/corrected.json

Alternatively, install the wheel from the [release page](https://github.com/volkan-creator/locale-check/releases/latest)
with pip. The standalone Python file works without installation.

## Check translations in pull requests

Save this workflow in .github/workflows/translations.yml in your project.
Replace the two file paths with your own. The action reads the catalogs
on the runner. It requires Bash and Python 3.10 or newer.

```yaml
name: Translations
on: [pull_request]
permissions:
  contents: read
jobs:
  translations:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - uses: volkan-creator/locale-check@v0.2.1
        with:
          source: locales/en.json
          target: locales/target.json
```

To check a single section, add `under: /cart` below `target` with the same
indentation. The command line also accepts multiple sections.

    locale-check source.json target.json --under /cart --under /checkout --json

Use JSON Pointer paths. Write `~1` for a literal slash and `~0` for a tilde.
A pointer that is invalid or absent from the source exits 2. A missing
or mistyped parent in the translation is reported once, even when two
selected keys share that parent.

Use `--allow-extra` when a regional translation adds its own keys. It skips
target-only keys at any depth in both terminal and JSON output. Missing source
keys and other translation problems still fail the check.

    locale-check source.json target.json --allow-extra --json

## Interpret results

| Exit code | Meaning |
| --- | --- |
| 0 | No differences detected by these checks |
| 1 | Review the reported keys |
| 2 | Invalid input, file error or invalid command |

Use UTF-8 JSON objects with string leaves. Nested objects are supported.
Duplicate keys, arrays and non-string leaves are rejected. Missing or extra
subtrees are reported once at their root.

The checker compares occurrences of `{0}`, `{name}` and `{{user.name}}`
regardless of order. It treats simple brace tokens as variables even when
used literally. It does not parse ICU plurals, escaping rules, printf or HTML.
Locale-specific keys and repeated variables can be intentional. Review
findings with a speaker of the language.

## Contribute

[Try five translation errors in one example](CONTRIBUTING.md) · [Ask a question](https://github.com/volkan-creator/locale-check/discussions/12)

[Report a false positive](https://github.com/volkan-creator/locale-check/issues/new?template=translation-check.yml)
with an invented example, or [choose a starter issue](https://github.com/volkan-creator/locale-check/issues?q=is%3Aopen+label%3A%22good+first+issue%22).
The [contributor guide](CONTRIBUTING.md) explains how to reproduce a bug
and run the tests. MIT licensed.
