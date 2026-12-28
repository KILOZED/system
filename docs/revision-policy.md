# Revision Policy

## Purpose

This document defines how numbered KILOZED items are revised, how revisions are identified and recorded, and how product releases identify the revisions they contain.

Part numbers are defined in [Part Numbering](part-numbering.md). Release procedures are defined in the release process.

## New Part Number or New Revision

| Change | Result |
| --- | --- |
| Interchangeable with the previous revision in every existing use (form, fit, and function preserved). | New revision of the same part number. |
| Not interchangeable in any existing use, such as changed mating geometry, mounting provisions, connector pinout, or electrical behavior. | New part number. The previous record is marked `obsolete` and may reference the replacement through `superseded_by`. |

When in doubt, assign a new part number.

## Revision Identifiers

- Items in development carry no revision identifier.
- The first released revision is `A`.
- Subsequent revisions follow the sequence `A`, `B`, `C`, `D`, `E`, `F`, `G`, `H`, `J`, `K`, `L`, `M`, `N`, `P`, `R`, `T`, `U`, `V`, `W`, `Y`, then `AA`, `AB`, and so on.
- The letters `I`, `O`, `Q`, `S`, `X`, and `Z` are not used, to avoid confusion with numerals.
- In documentation and bills of materials, a revision is written as `KZ-00003 rev B`.

## Recording Revisions

A revision is established by a Git tag in the repository that is the design authority for the item.

```text
kz-NNNNN-R
```

- Tags are lowercase, for example `kz-00003-b`.
- The tagged commit contains the authoritative source files and exported files for that revision.
- Released tags are never moved or deleted. Any change to a released item requires a new revision or a new part number.
- Revision history is not duplicated in the part registry.

## Source Files and Exports

- Native CAD and EDA source files are the design authority. Exported files, such as STEP, STL, 3MF, and fabrication outputs, are derived from the source in the same tagged commit.
- Files within the repository keep stable working filenames across revisions, so that assemblies and references remain valid. Their revision is identified by the Git tag.
- Files distributed outside the repository, such as release packages and downloads, are named with the part number and revision, for example `kz-00003-b.step`.

## Firmware

A firmware revision is established by a tag in its design authority repository, like that of any other item.

- The tagged commit contains the firmware source. The binary image that is programmed is published with the tag's GitHub release, so that the tag of a fork can stay on the upstream commit it adopts.
- In a fork of firmware developed by others, each revision tag is placed on the commit of the upstream release it adopts, and the release notes name that upstream version.
- A firmware change that is interchangeable in every existing use is a new revision. A change that is not, such as a change to the hardware it requires or the interfaces it presents, requires a new part number.
- A programmed part states the firmware revision it carries, as the exception to revision-free bills of materials defined in [Bills of Materials](bills-of-materials.md#rules). A new firmware revision therefore requires a new revision of every programmed part that adopts it.

## Documents

A document revision is established by a tag in the design repository that holds its source, like that of any other item.

- Drafts carry no revision. They are marked `Draft` with their date.
- Any change to a released document, including a correction, requires a new revision.
- A document's revisions are independent of the revisions of the items it describes. Each revision states which items and revisions it covers.
- A translation is revised independently of the document it translates. Each revision of a translation states the revision of the document it was translated from.

## Assemblies and Bills of Materials

[Bills of materials](bills-of-materials.md) reference part numbers without revisions. Any released revision of a part is acceptable within an assembly unless the assembly states otherwise. A component revision therefore does not by itself require an assembly revision.

The exact revision of each item in a product is fixed by the product configuration manifest.

## Part Marking

KILOZED-designed fabricated parts and PCBs carry their part number and revision where practicable, for example `KZ-00003 B`.

- Markings are placed on a surface that is not visible in normal use.
- Updating the marking is part of each revision.
- Parts in development may be marked with the part number only.
- Programmed parts are marked with their part number and revision, for example with a label, because a programmed device cannot be told apart from a blank one by eye. The label also states the firmware's part number and revision, and carries the link to its firmware information defined in [Part Numbering](part-numbering.md#firmware-and-programmed-parts).
- Documents carry their part number, revision, and date on every page, for example `KZ-00029 rev A, 2027-01-15`. Drafts carry the part number, `Draft`, and the date. The first page also names the items and revisions the document covers.

## Product Releases

Each product has an independent release series, identified by a tag in the system repository.

```text
<configuration>-vMAJOR.MINOR
```

For example, `classic-v1.0` and `enhanced-v1.0`.

| Increment | When |
| --- | --- |
| `MAJOR` | An item is replaced by a non-interchangeable part number, or compatibility with external items such as motherboards or expansion boards changes. |
| `MINOR` | Items are revised while remaining interchangeable, or documentation changes. |

A product release identifies:

- Every numbered item and its exact revision, in the product configuration manifest.
- The revision tags in each design repository, which fix the exact source and exported files of each item.
- The changes since the previous release, in the changelog.

The release package includes the exported files, bill of materials, and license.

## Related Documentation

- [Part Numbering](part-numbering.md)
- [Configuration Manifests](configuration-manifests.md)
- [Bills of Materials](bills-of-materials.md)
- [Product Architecture](product-architecture.md)
- [Production Testing](production-testing.md)
- [Repository Structure](repository-structure.md)
