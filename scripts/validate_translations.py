import argparse
import collections
import csv
import re
import sys
from pathlib import Path


TOKEN_PATTERN = re.compile(r"\[[^\]\r\n]+\]|</?[^>\r\n]+>|BUTTON:[A-Z0-9_]+|\{[^{}\r\n]+\}")


def load_table(path, id_column, text_column):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or not {id_column, text_column}.issubset(reader.fieldnames):
            raise ValueError(f"{path}: missing required columns {id_column!r} and {text_column!r}")
        rows = list(reader)
    counts = collections.Counter(row[id_column] for row in rows)
    duplicates = sorted(key for key, count in counts.items() if count > 1)
    if duplicates:
        raise ValueError(f"{path}: duplicate IDs: {', '.join(duplicates)}")
    if "" in counts:
        raise ValueError(f"{path}: empty ID")
    return {row[id_column]: row[text_column] or "" for row in rows}


def main():
    parser = argparse.ArgumentParser(description="Validate translated CSV IDs and common game tokens.")
    parser.add_argument("source")
    parser.add_argument("translation")
    parser.add_argument("--id-column", default="ID")
    parser.add_argument("--source-column", default="English")
    parser.add_argument("--target-column", default="Persian")
    args = parser.parse_args()
    try:
        source = load_table(args.source, args.id_column, args.source_column)
        target = load_table(args.translation, args.id_column, args.target_column)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    missing = sorted(source.keys() - target.keys())
    extra = sorted(target.keys() - source.keys())
    empty = sorted(key for key in source.keys() & target.keys() if source[key].strip() and not target[key].strip())
    mismatched = sorted(key for key in source.keys() & target.keys() if TOKEN_PATTERN.findall(source[key]) != TOKEN_PATTERN.findall(target[key]))
    for label, items in (("Missing IDs", missing), ("Unexpected IDs", extra), ("Empty translations", empty), ("Token mismatches", mismatched)):
        print(f"{label} ({len(items)}): {', '.join(items) if items else 'none'}")
    print(f"Source rows: {len(source)}; translation rows: {len(target)}")
    return 1 if missing or extra or empty or mismatched else 0


if __name__ == "__main__":
    raise SystemExit(main())
