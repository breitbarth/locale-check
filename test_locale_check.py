import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from locale_check import compare, main, read


class Tests(unittest.TestCase):
    def test_order_and_spaces(self):
        self.assertEqual(list(compare({"a": "{0} {{ user }}"}, {"a": "{{user}} {0}"})), [])

    def test_repeated_and_renamed(self):
        result, = compare({"a": "{0}{0}"}, {"a": "{0}{1}"})
        self.assertEqual(result["missing"], ["{0}"])
        self.assertEqual(result["unexpected"], ["{1}"])

    def test_brace_style(self):
        self.assertTrue(list(compare({"key": "{{name}}"}, {"key": "{name}"})))

    def test_structure(self):
        issues = compare({"a": {"~/": "hi"}, "b": {}, "c": "x"},
                         {"a": {"~/": " "}, "b": "x", "d": "y"})
        self.assertEqual([(i["path"], i["issue"]) for i in issues],
                         [("/a/~0~1", "blank"), ("/b", "type"),
                          ("/c", "missing"), ("/d", "extra")])

    def test_invalid(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.json"
            for raw in ('{"a":"x","a":"y"}', '[]', '{"a":null}', '{'):
                path.write_text(raw, encoding="utf8")
                with self.assertRaises(ValueError):
                    read(path)

    def test_cli(self):
        examples = Path(__file__).parent / "examples"
        for name, code in [("tr", 0), ("broken", 1), ("absent", 2)]:
            output = io.StringIO()
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main([str(examples/"en.json"),
                                       str(examples/(name+".json")), "--json"]), code)
            if code != 2:
                self.assertEqual(len(json.loads(output.getvalue())), code * 2)
