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
| `firmware`  | Firmware image programmed into a device, such as the video firmware of the ZX-Wespi module. |
| `document`  | Document supplied with an item, printed or as a file, such as an assembly guide or a user manual. |
| `kit`       | Set of numbered items supplied together for assembly by the recipient.                      |
| `product`   | Top-level assembly of a complete product, such as KILOZED (Classic).                        |

## Assignment Rules

### Items That Receive a Part Number

Every item that a person picks, packs, or fits receives a part number, so that bins, pick lists, bills of materials, and the inventory all identify it by the same short number. This includes every electronic component on a board that is assembled by hand or supplied loose in a kit, such as resistors, capacitors, integrated circuits, sockets, and connectors.

Components fitted only by a contract manufacturer, and never stocked or handled by KILOZED, may be identified by manufacturer and manufacturer part number alone. A component stocked by KILOZED, or supplied in a kit, receives a part number.

### Product-Specific and Shared Items

A component used by more than one product retains a single part number when it is verified as interchangeable in each product. Product-specific, non-interchangeable designs receive separate part numbers. Classic and Enhanced share no mechanical components; their mechanical parts therefore receive separate part numbers.

Product membership is recorded in the product configuration manifests, not in the part number or registry record.

### PCB and PCBA

A bare PCB and its populated assembly receive separate part numbers. The PCBA record references the PCB it is built from. Differently populated assemblies of the same bare PCB receive separate PCBA part numbers.

### Purchased Items

Purchased items receive KZ part numbers. The part number identifies the item's required form, fit, and function; the registry record lists one or more approved manufacturer part numbers that satisfy it.

- Adding or removing an approved source does not change the part number.
- A source that is not interchangeable with the existing approved sources requires a new part number.
- Components with the same form, fit, and function share one part number across all boards and products, such as every 10 kΩ resistor of the same size, tolerance, and power rating.
- In KiCad schematics, the part number is carried in the symbol's `IPN` field, as defined in [Bills of Materials](bills-of-materials.md).
- An item cut from longer stock, such as a pin header broken from a breakaway strip, is numbered by the length fitted, so that bills of materials count whole items. Its approved source names the stock it is cut from, with a note on how it is cut.

### Firmware and Programmed Parts

Firmware receives a part number of category `firmware`. A device programmed with firmware differs in function from the blank device, so the programmed device receives its own part number.

- A programmed part is registered as an `assembly`. Its [bill of materials](bills-of-materials.md) lists the blank device and the firmware, each with quantity 1.
- The blank device keeps its own part number, usually a `purchased` item, so that blank and programmed stock are counted separately.
- A firmware record names the KILOZED repository that is its design authority. Its revisions are tagged there, as defined in the [Revision Policy](revision-policy.md#firmware).
- Firmware developed by others is maintained in a KILOZED fork of its upstream repository. The fork keeps the exact source of every revision that KILOZED supplies available, as the firmware's license may require, and its README credits the original authors.
- Every programmed part that KILOZED supplies, alone or within a kit or assembly, is accompanied by the firmware's name, revision, and license, and a link to its source in the design authority repository.
  - The revision is given on the part's label, as defined in the [Revision Policy](revision-policy.md#part-marking).
  - The name, license, and source link are given in the user manual of the item the part is supplied with, so that a new firmware revision does not require a new revision of the manual.
  - The label also carries a link to a page that gives this information, so that a part supplied on its own, or separated from its manual, is covered.

### Documents

A document that KILOZED supplies with an item, such as an assembly guide or a user manual, receives a part number of category `document`.

Engineering records of an item, such as its bill of materials, schematic, drawings, and fabrication files, are part of that item's revision and receive no part number of their own.

- A document is numbered on its own, not under the item it describes, so that one document can serve several kits and be revised without revising them.
- Each document has one purpose. An assembly guide explains how to build an item, and a user manual how to fit and use it, so that an item supplied assembled is packed with its user manual alone.
- A list of a kit's contents is a page of the kit's assembly guide, not a separate document.
- Each language is a separate part number, because printed copies in different languages are stocked and packed as different items. A translation is registered when work on it starts, and its record names the part number of the document it translates in `notes`.
- A document record names the design repository that holds its source. Its revisions are tagged there, as defined in the [Revision Policy](revision-policy.md#documents).
- A printed document packed with a kit is listed in the kit's [bill of materials](bills-of-materials.md).

### External Items

Original ZX81 and TS-1000 motherboards and other items supplied by the builder are not KILOZED parts and do not receive part numbers. [Bills of materials](bills-of-materials.md) list them by description, with no part number.

### Commercial SKUs

Commercial SKUs are not engineering part numbers. They identify what Code Surfer LLC offers for sale, and follow their own scheme.

```text
KZS-NNNNN
```

- `KZS-` prefix followed by five decimal digits, zero-padded, assigned sequentially from `KZS-00001`. The prefix keeps SKUs from being mistaken for part numbers.
- SKUs are non-significant and permanent, like part numbers: never reused, even after the offer is discontinued.
- Each SKU supplies exactly one numbered item, in a stated quantity: usually a `kit` or `product`, or a single item sold on its own, such as a spare `part` or a pack of a `purchased` item.
- An SKU may add variant attributes that do not affect form, fit, or function, such as colour. Any difference in form, fit, or function requires its own part number, never only an SKU variant.
- SKUs carry no revision. The revision supplied is recorded per shipment by the inventory, from the stock that is shipped.
- SKUs, prices, and stock are maintained in Code Surfer's inventory system, not in this repository. Public SKU names use the product names `KILOZED` and `KILOZED-E`.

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
- The next number is the highest assigned number plus one. Gaps are not filled, except by the item a number was reserved for. A reservation is recorded in `CHANGELOG.md`.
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
| `repository`    | For designed items, firmware, documents, and kits | KILOZED repository that is the design authority, and that holds the item's [bill of materials](bills-of-materials.md) where it has one. |
| `pcb`           | For `pcba`           | Part number of the bare PCB.                                                |
| `sources`       | For `purchased`      | Approved sources, each with `manufacturer` and `mpn`, and optional `notes`. |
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
- [Bills of Materials](bills-of-materials.md)
- [Repository Structure](repository-structure.md)
