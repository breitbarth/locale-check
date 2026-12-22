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


def validate_pointers(source, pointers):
    for pointer in pointers:
        if pointer and not pointer.startswith("/"):
            raise ValueError(f"invalid JSON Pointer {pointer!r}")
        node = source
        for raw in pointer.split("/")[1:] if pointer else []:
            if re.search(r"~(?![01])", raw):
                raise ValueError(f"invalid JSON Pointer {pointer!r}")
            key = raw.replace("~1", "/").replace("~0", "~")
            if not isinstance(node, dict) or key not in node:
                raise ValueError(f"JSON Pointer {pointer!r} not found in source")
            node = node[key]


def under(path, pointers):
    # A validated source path can be blocked by a missing or mistyped parent.
    return not pointers or any(
        not pointer or path == pointer or path.startswith(pointer + "/")
        or pointer.startswith(path + "/")
        for pointer in pointers)


def terminal_path(path):
    """Quote a pointer without hiding printable characters the stream supports."""
    quoted = json.dumps(path, ensure_ascii=False)
    # JSON already escapes C0 controls, but leaves e.g. U+0085 and U+2028 raw.
    if not quoted.isprintable():
        quoted = "".join(c if c.isprintable() else json.dumps(c)[1:-1] for c in quoted)
    encoding = getattr(sys.stdout, "encoding", None)
    if encoding:
        try:
            quoted.encode(encoding)
        except UnicodeEncodeError:
            return json.dumps(path)
    return quoted


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--allow-extra", action="store_true",
                        help="ignore keys found only in the target at any depth")
    parser.add_argument("--under", action="append", default=[], metavar="POINTER",
                        help="check this source JSON Pointer and report missing "
                             "or mistyped parents too (repeatable)")
    args = parser.parse_args(argv)
    catalogs = []
    for path in (args.source, args.target):
        try:
            catalogs.append(read(path))
        except (OSError, ValueError, RecursionError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            return 2
    try:
        validate_pointers(catalogs[0], args.under)
    except ValueError as error:
        print(f"{args.source}: {error}", file=sys.stderr)
        return 2
    findings = [item for item in compare(*catalogs)
                if under(item["path"], args.under)
                and not (args.allow_extra and item["issue"] == "extra")]
    if args.json:
        print(json.dumps(findings, indent=2))
    else:
        for item in findings:
            detail = ""
            if item["issue"] == "placeholders":
                detail = f" missing={item['missing']} unexpected={item['unexpected']}"
            print(item["issue"], terminal_path(item["path"]) + detail)
        print(f"{len(findings)} finding(s)")
    return int(bool(findings))


if __name__ == "__main__":
    sys.exit(main())
