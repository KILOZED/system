# Part Numbering

## Purpose

This document defines how engineering part numbers are structured, assigned, and recorded across the KILOZED product family.

## Principles

- Each part number identifies exactly one item and is unique across all KILOZED repositories and products.
- Part numbers are non-significant: they carry no meaning about category, product, subsystem, repository, or file location.
- Part numbers are permanent. A number is never reassigned or reused, even after the item becomes obsolete.
- Part numbers are independent of revisions, Git commits, product release versions, and commercial SKUs.
- Interchangeable items share one part number; non-interchangeable items receive separate part numbers.

## Format

```text
KZ-NNNNN
```

- `KZ-` prefix followed by five decimal digits, zero-padded.
- Assigned sequentially, starting at `KZ-00001`.
- Written in uppercase in documentation, bills of materials, and markings.
- Revisions are not part of the number. Revision notation is defined in the [Revision Policy](revision-policy.md).

## Categories

Every part number is assigned one category. The category is recorded in the registry, not encoded in the number.

| Category    | Description                                                                                 |
| ----------- | ------------------------------------------------------------------------------------------- |
| `part`      | KILOZED-designed fabricated part, such as a printed enclosure component or switch plate.     |
| `pcb`       | Bare printed circuit board.                                                                 |
| `pcba`      | Printed circuit board assembly: a bare PCB with components fitted.                          |
| `assembly`  | Assembly of other numbered items, including cable assemblies and the keyboard assembly.     |
| `purchased` | Commercially available item, such as a key switch, keycap, threaded insert, or fastener.    |
| `kit`       | Set of numbered items supplied together for assembly by the recipient.                      |
| `product`   | Top-level assembly of a complete product, such as KILOZED (Classic).                        |

## Assignment Rules

### Product-Specific and Shared Items

A component used by more than one product retains a single part number when it is verified as interchangeable in each product. Product-specific, non-interchangeable designs receive separate part numbers. Classic and Enhanced share no mechanical components; their mechanical parts therefore receive separate part numbers.

Product membership is recorded in the product configuration manifests, not in the part number or registry record.

### PCB and PCBA

A bare PCB and its populated assembly receive separate part numbers. The PCBA record references the PCB it is built from. Differently populated assemblies of the same bare PCB receive separate PCBA part numbers.

### Purchased Items

Purchased items receive KZ part numbers. The part number identifies the item's required form, fit, and function; the registry record lists one or more approved manufacturer part numbers that satisfy it.

- Adding or removing an approved source does not change the part number.
- A source that is not interchangeable with the existing approved sources requires a new part number.

### External Items

Original ZX81 and TS-1000 motherboards and other items supplied by the builder are not KILOZED parts and do not receive part numbers. Bills of materials identify them as builder-supplied items.

### Commercial SKUs

Commercial SKUs are not engineering part numbers and follow a separate scheme. Each SKU references the part number of the kit or product it supplies.

### New Part Number or New Revision

A change that preserves interchangeability with all existing uses of an item is a revision of the same part number. A change that breaks interchangeability in any use requires a new part number. Detailed criteria are defined in the [Revision Policy](revision-policy.md).

## Part Registry

The registry in the system repository is the sole authority for part number assignment.

```text
system/parts/
├── kz-00001.yaml
├── kz-00002.yaml
└── ...
```

- Each part number has one YAML record, named after the part number in lowercase.
- A part number is assigned when its record is merged into the `main` branch of the system repository. Numbers proposed on other branches are provisional and are renumbered if a conflicting number is merged first.
- The next number is the highest assigned number plus one. Gaps are not filled.
- Records are never deleted. Obsolete or superseded items retain their record with an updated status.

### Record Format

```yaml
number: KZ-00000
name: Case, monobody, Classic
category: part
status: development
description: Monobody enclosure accommodating the motherboard, carrier board, keyboard assembly, and top hatch.
repository: mechanical
```

| Field           | Required             | Description                                                                 |
| --------------- | -------------------- | --------------------------------------------------------------------------- |
| `number`        | Yes                  | Part number; must match the filename.                                       |
| `name`          | Yes                  | Short descriptive name, general noun first. Names may change; the number does not. |
| `category`      | Yes                  | One of the categories defined above.                                        |
| `status`        | Yes                  | `development`, `active`, or `obsolete`.                                     |
| `description`   | Yes                  | One-sentence description of the item.                                       |
| `repository`    | For designed items   | KILOZED repository that is the design authority.                            |
| `pcb`           | For `pcba`           | Part number of the bare PCB.                                                |
| `sources`       | For `purchased`      | Approved sources, each with `manufacturer` and `mpn`.                       |
| `superseded_by` | Optional             | Part number of the replacement item.                                        |
| `notes`         | Optional             | Additional information.                                                     |

Purchased item example:

```yaml
number: KZ-00000
name: Insert, threaded, M3
category: purchased
status: active
description: Heat-set threaded insert for keyboard mounting.
sources:
  - manufacturer: Example Manufacturer
    mpn: EXAMPLE-MPN
```

`KZ-00000` and the values above are illustrative only and are never assigned.

Records are validated by `scripts/validate.py`, which runs automatically on every push and pull request. To run it locally:

```sh
pip install pyyaml
python3 scripts/validate.py
```

## Related Documentation

- [Product Architecture](product-architecture.md)
- [Revision Policy](revision-policy.md)
- [Repository Structure](repository-structure.md)
