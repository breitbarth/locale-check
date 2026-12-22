# Locale Check

Catch missing text and broken interpolation variables before shipping a translation.
Runs locally using Python 3.10+ and its standard library. Files stay on your machine.

From this directory, try the broken Turkish example and then the corrected one.

    python locale_check.py examples/en.json examples/broken.json
    python locale_check.py examples/en.json examples/tr.json --json
    python -m unittest -v

The first command reports a missing {0} in /cart/label and a blank /cart/pay.
The second prints an empty JSON array. Replace the paths with your reference
and translated files to check your app. Use --json for machine-readable results.

## Input and results

Use UTF-8 JSON objects with string leaves. Nested objects are supported.
Duplicate keys, arrays and non-string leaves are rejected. Paths use JSON Pointer.
A missing or extra subtree is reported once at its root.

Exit code 0 means no findings, 1 means review differences, and 2 means an input
or command error. In CI, run the comparison after checking out your repository
and setting up Python.

The checker compares occurrences of {0}, {name} and {{user.name}} regardless
of order. It treats simple brace tokens as variables even when used literally.
It does not parse ICU plurals, escaping rules, printf or HTML. Locale-specific
keys and repeated variables can be intentional. Review findings with a speaker
of the language. A clean report cannot establish translation accuracy.

See [CONTRIBUTING.md](CONTRIBUTING.md) for ways to help. MIT licensed.
