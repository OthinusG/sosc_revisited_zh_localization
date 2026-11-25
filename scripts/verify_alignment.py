#!/usr/bin/env python3
"""Validate the Switch text extraction and the module TSV translations."""

import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

TSV = Path(__file__).resolve().parents[1] / "tsv"
MASTER = TSV / "swordcity_full_text_bilingual_jp_zh.tsv"
FIELDS = (
    "stable_id", "module", "source_file", "location", "encoding",
    "max_bytes", "controls", "jp", "zh", "en_ref",
)
TRANSLATION_COLUMN = FIELDS.index("zh")
ESCAPES = {"\\": "\\", "t": "\t", "r": "\r", "n": "\n"}
CONTROL_PATTERNS = {
    "01_eventtext_jp": re.compile(r"@0r(?:Open|HP|Defend)?|@y[0-9]|@i|@n"),
    "02_tablepack_jp": re.compile(r"\n|%s"),
    "03_tutorial_jp": re.compile(r"@[03]r"),
    "04_main_exe_ui_jp": re.compile(r"\n|%(?:02d|[sd])"),
    "05_readme_jp": re.compile(r"\n"),
}


def read_tsv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        if stream.read(1) != "\ufeff":
            raise ValueError(f"{path.name}: missing UTF-8 BOM")
        reader = csv.reader(stream, delimiter="\t", strict=True)
        if next(reader, None) != list(FIELDS):
            raise ValueError(f"{path.name}: unexpected TSV header")
        for row in reader:
            if len(row) != len(FIELDS):
                raise ValueError(f"{path.name}:{reader.line_num}: unexpected field count")
            if re.search(r"[\t\r\n]", row[TRANSLATION_COLUMN]):
                raise ValueError(f"{path.name}:{reader.line_num}: use escapes for tabs and line breaks in zh")
            yield dict(zip(FIELDS, row))


def decode_text(value):
    return re.sub(r"\\(.)?", lambda match: ESCAPES[match[1]], value)


def main():
    summary = json.loads((TSV / "extraction_summary.json").read_text(encoding="utf-8"))
    baseline = json.loads(MASTER.with_suffix(".json").read_text(encoding="utf-8"))
    master = list(read_tsv(MASTER))
    if len(master) != len(baseline) or len(master) != summary["total_records"]:
        raise ValueError("Extraction record counts differ")
    if len({row["stable_id"] for row in master}) != len(master):
        raise ValueError("Duplicate stable_id in the extraction")

    modules = defaultdict(list)
    for row, record in zip(master, baseline):
        expected = dict(row)
        for field in ("jp", "zh", "en_ref"):
            expected[field] = decode_text(row[field])
        expected["max_bytes"] = int(row["max_bytes"])
        if any(record[field] != expected[field] for field in FIELDS if field != "controls"):
            raise ValueError(f"{row['stable_id']}: TSV and JSON baselines differ")
        if " ".join(record["controls"]) != row["controls"]:
            raise ValueError(f"{row['stable_id']}: TSV and JSON control metadata differs")
        if CONTROL_PATTERNS[row["module"]].findall(expected["jp"]) != record["controls"]:
            raise ValueError(f"{row['stable_id']}: control pattern disagrees with the extraction")
        modules[row["module"]].append(row)

    counts = {module: len(rows) for module, rows in modules.items()}
    paths = {path.stem: path for path in (TSV / "by_module").glob("*.tsv")}
    if counts != summary["module_counts"] or paths.keys() != modules.keys():
        raise ValueError("Module files or record counts differ from the extraction summary")

    errors = warnings = 0
    for module, original in modules.items():
        current = list(read_tsv(paths[module]))
        if len(current) != len(original):
            raise ValueError(f"{module}: expected {len(original)} rows, found {len(current)}")
        translated = 0
        for row, source in zip(current, original):
            stable_id = source["stable_id"]
            if any(row[field] != source[field] for field in FIELDS if field != "zh"):
                raise ValueError(f"{module}: {stable_id}: baseline fields or row order changed")
            if not row["zh"].strip():
                continue
            translated += 1
            try:
                text = decode_text(row["zh"])
            except KeyError:
                print(f"ERROR {stable_id}: invalid TSV escape", file=sys.stderr)
                errors += 1
                continue

            controls = CONTROL_PATTERNS[module]
            if controls.findall(text) != controls.findall(decode_text(source["jp"])):
                print(f"ERROR {stable_id}: control tokens changed", file=sys.stderr)
                errors += 1

            limit = int(row["max_bytes"])
            try:
                size = len(text.encode(row["encoding"]))
            except UnicodeEncodeError:
                warning = f"text cannot be encoded as {row['encoding']}"
            else:
                warning = f"{size} bytes exceeds limit of {limit}" if 0 < limit < size else ""
            if warning:
                warnings += 1
                if warnings <= 10:
                    print(f"WARNING {stable_id}: {warning}", file=sys.stderr)
        print(f"{module}: {translated:,}/{len(current):,} translated")

    print(f"{len(master):,} records checked, {errors:,} errors, {warnings:,} packaging warnings")
    return bool(errors)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, csv.Error) as exc:
        sys.exit(f"ERROR: {exc}")
