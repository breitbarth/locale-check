"""Compare JSON translation keys and interpolation variables offline."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

TOKEN = re.compile(r"(?<!\{)(?:\{\{\s*([\w.-]+)\s*\}\}|\{([\w.-]+)\})(?!\})")


def tokens(value):
    return Counter("{{" + double + "}}" if double else "{" + single + "}"
                   for double, single in TOKEN.findall(value))


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key!r}")
        result[key] = value
    return result


def read(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)

    def validate(obj, pointer):
        if not isinstance(obj, dict):
            raise ValueError(f"expected object at {pointer or 'root'}")
        for key, value in obj.items():
            if not isinstance(value, str):
                validate(value, child(pointer, key))
    validate(data, "")
    return data


def child(pointer, key):
    return pointer + "/" + key.replace("~", "~0").replace("/", "~1")


def compare(source, target, pointer=""):
    for key in sorted(source.keys() | target.keys()):
        path = child(pointer, key)
        if key not in source:
            yield dict(path=path, issue="extra")
        elif key not in target:
            yield dict(path=path, issue="missing")
        elif type(source[key]) is not type(target[key]):
            yield dict(path=path, issue="type")
        elif isinstance(source[key], dict):
            yield from compare(source[key], target[key], path)
        elif source[key].strip() and not target[key].strip():
            yield dict(path=path, issue="blank")
        else:
            before, after = tokens(source[key]), tokens(target[key])
            if before != after:
                yield dict(path=path, issue="placeholders",
                           missing=sorted((before-after).elements()),
                           unexpected=sorted((after-before).elements()))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    catalogs = []
    for path in (args.source, args.target):
        try:
            catalogs.append(read(path))
        except (OSError, ValueError, RecursionError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            return 2
    findings = list(compare(*catalogs))
    if args.json:
        print(json.dumps(findings, indent=2))
    else:
        for item in findings:
            detail = ""
            if item["issue"] == "placeholders":
                detail = f" missing={item['missing']} unexpected={item['unexpected']}"
            print(item["issue"], json.dumps(item["path"]) + detail)
        print(f"{len(findings)} finding(s)")
    return int(bool(findings))


if __name__ == "__main__":
    sys.exit(main())
