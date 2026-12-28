#!/usr/bin/env python3
"""Validate the KILOZED part registry, configuration manifests and bills of materials.

Checks parts/*.yaml, configurations/*.yaml and every bom/kz-*.csv against the
rules in docs/part-numbering.md, docs/configuration-manifests.md and
docs/bills-of-materials.md.

Usage:
  python3 scripts/validate.py              # this repository
  python3 scripts/validate.py --repo PATH  # also the BOMs of a design repository checkout
  python3 scripts/validate.py --repo PATH --repository NAME  # if the folder name differs
Requires PyYAML (pip install pyyaml).
"""

import argparse
import csv
import io
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

NUMBER = re.compile(r"^KZ-\d{5}$")
REVISION = re.compile(r"^[A-HJ-NPRT-WY]+$")
FIRMWARE_REVISION = re.compile(r"\brev [A-HJ-NPRT-WY]+\b")
RELEASE = re.compile(r"^(?P<config>[a-z]+)-v\d+\.\d+$")

CATEGORIES = {"part", "pcb", "pcba", "assembly", "purchased", "firmware", "document", "kit", "product"}
DESIGNED = {"part", "pcb", "pcba", "assembly", "firmware", "document", "product"}
NEEDS_REPOSITORY = DESIGNED | {"kit"}
HAS_BOM = {"pcba", "assembly", "kit", "product"}
STATUSES = {"development", "active", "obsolete"}
REPOSITORIES = {"system", "mechanical", "keyboard", "zx-wespi-carrier", "sram", "zx-iot-video"}
CONFIGURATIONS = {"classic", "enhanced"}

PART_REQUIRED = {"number", "name", "category", "status", "description"}
PART_OPTIONAL = {"repository", "pcb", "sources", "superseded_by", "notes"}
MANIFEST_FIELDS = {"configuration", "product", "release", "items"}
ITEM_FIELDS = {"number", "revision"}
BOM_COLUMNS = ["IPN", "Quantity", "Description", "Reference", "Value", "Footprint", "Manufacturer", "MPN", "Phantom"]
BOM_REQUIRED = {"IPN", "Quantity"}

errors = []


def error(path, message):
    try:
        shown = path.relative_to(ROOT)
    except ValueError:
        shown = path
    errors.append(f"{shown}: {message}")


def load(path):
    try:
        data = yaml.safe_load(path.read_text())
    except yaml.YAMLError as exc:
        error(path, f"invalid YAML: {exc}")
        return None
    if not isinstance(data, dict):
        error(path, "must contain a mapping")
        return None
    return data


def check_parts():
    parts = {}
    for path in sorted((ROOT / "parts").glob("*")):
        if path.suffix != ".yaml":
            error(path, "unexpected file; records must be .yaml")
            continue
        record = load(path)
        if record is None:
            continue

        for field in sorted(PART_REQUIRED - record.keys()):
            error(path, f"missing required field '{field}'")
        for field in sorted(record.keys() - PART_REQUIRED - PART_OPTIONAL):
            error(path, f"unknown field '{field}'")

        number = record.get("number")
        if not isinstance(number, str) or not NUMBER.match(number):
            error(path, f"invalid part number {number!r}")
            continue
        if number == "KZ-00000":
            error(path, "KZ-00000 is reserved for examples")
        if path.name != f"{number.lower()}.yaml":
            error(path, f"filename must be {number.lower()}.yaml")

        category = record.get("category")
        if category not in CATEGORIES:
            error(path, f"unknown category {category!r}")
        if record.get("status") not in STATUSES:
            error(path, f"unknown status {record.get('status')!r}")

        repository = record.get("repository")
        if category in NEEDS_REPOSITORY and repository is None:
            error(path, "designed items, firmware, documents and kits require 'repository'")
        if repository is not None and repository not in REPOSITORIES:
            error(path, f"unknown repository {repository!r}")

        if category == "pcba" and "pcb" not in record:
            error(path, "pcba items require 'pcb'")
        if category != "pcba" and "pcb" in record:
            error(path, "'pcb' applies only to pcba items")

        if category == "purchased":
            sources = record.get("sources")
            if not isinstance(sources, list) or not sources:
                error(path, "purchased items require at least one source")
            else:
                for source in sources:
                    if not isinstance(source, dict) or not {"manufacturer", "mpn"} <= source.keys():
                        error(path, "each source requires 'manufacturer' and 'mpn'")
        elif "sources" in record:
            error(path, "'sources' applies only to purchased items")

        parts[number] = (path, record)

    for number, (path, record) in parts.items():
        pcb = record.get("pcb")
        if pcb is not None and parts.get(pcb, (None, {}))[1].get("category") != "pcb":
            error(path, f"'pcb' {pcb!r} is not a registered pcb item")
        replacement = record.get("superseded_by")
        if replacement is not None:
            if replacement not in parts:
                error(path, f"'superseded_by' {replacement!r} is not registered")
            if record.get("status") != "obsolete":
                error(path, "superseded items must have status 'obsolete'")

    return parts


def check_manifests(parts):
    for path in sorted((ROOT / "configurations").glob("*")):
        if path.suffix != ".yaml":
            error(path, "unexpected file; manifests must be .yaml")
            continue
        manifest = load(path)
        if manifest is None:
            continue

        for field in sorted(MANIFEST_FIELDS - manifest.keys()):
            error(path, f"missing required field '{field}'")
        for field in sorted(manifest.keys() - MANIFEST_FIELDS):
            error(path, f"unknown field '{field}'")

        configuration = manifest.get("configuration")
        if configuration not in CONFIGURATIONS:
            error(path, f"unknown configuration {configuration!r}")
        if path.stem != configuration:
            error(path, f"filename must be {configuration}.yaml")

        product = manifest.get("product")
        if product not in parts:
            error(path, f"product {product!r} is not registered")
        elif parts[product][1].get("category") != "product":
            error(path, f"{product} is not a product item")

        release = manifest.get("release")
        if release is not None:
            match = RELEASE.match(str(release))
            if not match or match.group("config") != configuration:
                error(path, f"release must be null or '{configuration}-vMAJOR.MINOR', not {release!r}")

        items = manifest.get("items")
        if not isinstance(items, list):
            error(path, "'items' must be a list")
            continue

        seen = set()
        for item in items:
            if not isinstance(item, dict):
                error(path, f"invalid item {item!r}")
                continue
            for field in sorted(item.keys() - ITEM_FIELDS):
                error(path, f"unknown item field '{field}'")
            number = item.get("number")
            if number in seen:
                error(path, f"{number} is listed more than once")
            seen.add(number)
            if number == product:
                error(path, f"{number} is the product and must not be listed in items")
            if number not in parts:
                error(path, f"{number!r} is not registered")
                continue

            category = parts[number][1].get("category")
            revision = item.get("revision")
            if category == "purchased":
                if revision is not None:
                    error(path, f"{number} is purchased and takes no revision")
            elif revision is None:
                error(path, f"{number} requires a revision")
            elif revision == "development":
                if release is not None:
                    error(path, f"{number} is in development; a release requires released revisions")
            elif not REVISION.match(str(revision)):
                error(path, f"{number} has invalid revision {revision!r}")


def read_bom(path):
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        error(path, "must be UTF-8")
        return None, None
    if text.startswith("\ufeff"):
        error(path, "must not start with a byte order mark")
        text = text[1:]
    if "\r" in text:
        error(path, "lines must end with a line feed only")
    reader = csv.reader(io.StringIO(text))
    try:
        rows = list(reader)
    except csv.Error as exc:
        error(path, f"invalid CSV: {exc}")
        return None, None
    if not rows:
        error(path, "empty file; a header row is required")
        return None, None
    header = rows[0]
    for column in header:
        if column not in BOM_COLUMNS:
            error(path, f"unknown column {column!r}")
    for column in BOM_REQUIRED:
        if column not in header:
            error(path, f"missing required column '{column}'")
    if len(set(header)) != len(header):
        error(path, "a column is repeated")
    if not BOM_REQUIRED <= set(header) or len(set(header)) != len(header):
        return None, None
    lines = []
    for number, row in enumerate(rows[1:], start=2):
        if not any(cell.strip() for cell in row):
            continue
        if len(row) != len(header):
            error(path, f"line {number}: {len(row)} fields, header has {len(header)}")
            continue
        lines.append((number, dict(zip(header, (cell.strip() for cell in row)))))
    return header, lines


def check_boms(parts, root, repository):
    count = 0
    for path in sorted(root.rglob("bom/*")):
        if any(part.startswith(".") for part in path.relative_to(root).parts):
            continue
        if path.suffix != ".csv" or not path.name.startswith("kz-"):
            error(path, "unexpected file; bills of materials must be kz-NNNNN.csv")
            continue
        number = path.stem.upper()
        if not NUMBER.match(number):
            error(path, "filename must be a part number, kz-NNNNN.csv")
            continue
        header, lines = read_bom(path)
        if header is None:
            continue
        count += 1

        if number not in parts:
            error(path, f"{number} is not registered")
            continue
        record = parts[number][1]
        category = record.get("category")
        if category not in HAS_BOM:
            error(path, f"{number} is a {category}; only PCBAs, assemblies, kits and products have a BOM")
            continue
        if record.get("repository") != repository:
            error(path, f"{number} names repository {record.get('repository')!r}; its BOM must be stored there")
        if not lines:
            error(path, "at least one line is required")
            continue

        seen = set()
        pcbs = []
        for line_number, line in lines:
            where = f"line {line_number}"
            quantity = line["Quantity"]
            if not quantity.isdigit() or int(quantity) < 1:
                error(path, f"{where}: quantity {quantity!r} must be a positive whole number")
            phantom = line.get("Phantom", "")
            if phantom not in ("", "yes"):
                error(path, f"{where}: Phantom must be 'yes' or empty, not {phantom!r}")

            item = line["IPN"]
            if not item:
                if category == "pcba":
                    error(path, f"{where}: every line of a PCBA BOM requires an IPN")
                elif not line.get("Description"):
                    error(path, f"{where}: a builder-supplied line requires a Description")
                if phantom:
                    error(path, f"{where}: a builder-supplied line cannot be Phantom")
                continue
            if not NUMBER.match(item):
                error(path, f"{where}: invalid IPN {item!r}")
                continue
            if item in seen:
                error(path, f"{where}: {item} is listed more than once")
            seen.add(item)
            if item == number:
                error(path, f"{where}: {item} cannot contain itself")
            if item not in parts:
                error(path, f"{where}: {item} is not registered")
                continue
            component = parts[item][1]
            kind = component.get("category")
            if kind == "product":
                error(path, f"{where}: {item} is a product and cannot be a component")
            if component.get("status") == "obsolete" and record.get("status") != "obsolete":
                error(path, f"{where}: {item} is obsolete")

            if category == "pcba":
                if kind == "pcb":
                    pcbs.append(item)
                    if quantity != "1":
                        error(path, f"{where}: the bare PCB must have quantity 1")
                elif kind not in ("purchased", "part"):
                    error(path, f"{where}: {item} is a {kind}; a PCBA contains its PCB and purchased or part items")

            if kind == "firmware":
                if category != "assembly":
                    error(path, f"{where}: {item} is firmware; it is listed only in assembly BOMs")
                if quantity != "1":
                    error(path, f"{where}: firmware must have quantity 1")
                if not FIRMWARE_REVISION.search(line.get("Description", "")):
                    error(path, f"{where}: the Description of {item} must state its revision, for example 'rev A'")

            if phantom:
                if category != "kit":
                    error(path, f"{where}: Phantom is used only in kit BOMs")
                elif kind not in ("pcba", "assembly"):
                    error(path, f"{where}: only PCBA and assembly lines can be Phantom")

            manufacturer, mpn = line.get("Manufacturer", ""), line.get("MPN", "")
            if manufacturer or mpn:
                if kind != "purchased":
                    error(path, f"{where}: Manufacturer and MPN apply only to purchased items")
                else:
                    approved = [(s.get("manufacturer"), s.get("mpn")) for s in component.get("sources") or [] if isinstance(s, dict)]
                    if not any((not manufacturer or manufacturer == m) and (not mpn or mpn == n) for m, n in approved):
                        error(path, f"{where}: {manufacturer or '?'} {mpn or '?'} is not an approved source of {item}")

        if category == "pcba":
            expected = record.get("pcb")
            if pcbs != [expected]:
                error(path, f"a PCBA BOM requires exactly one line for its bare PCB {expected}")
    return count


def main():
    parser = argparse.ArgumentParser(description="Validate the KILOZED part registry, manifests and BOMs.")
    parser.add_argument("--repo", type=Path, help="checkout of a design repository whose BOMs to validate")
    parser.add_argument("--repository", help="that repository's name, if its folder is named otherwise")
    args = parser.parse_args()

    parts = check_parts()
    check_manifests(parts)
    boms = check_boms(parts, ROOT, "system")
    if args.repo is not None:
        repo = args.repo.resolve()
        if not repo.is_dir():
            print(f"{args.repo}: not a directory")
            return 1
        boms += check_boms(parts, repo, args.repository or repo.name)
    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} error(s)")
        return 1
    print(f"OK: {len(parts)} part records, {boms} bills of materials, all manifests valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
