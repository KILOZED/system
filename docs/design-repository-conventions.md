# Design Repository Conventions

## Purpose

This document defines conventions common to all KILOZED design repositories: `mechanical`, `keyboard`, `zx-wespi-carrier`, and `sram`. Each repository documents its specific structure in `docs/repository-structure.md`.

Firmware forks, such as `zx-iot-video`, are not design repositories and keep their upstream content, as defined in [Repository Structure](repository-structure.md#firmware-repositories).

## Required Files

| File | Content |
| --- | --- |
| `README.md` | Repository purpose, product family where applicable, documentation links, license declaration, and copyright notice. |
| `LICENSE` | Complete, unmodified CERN-OHL-S-2.0 license text. |
| `CHANGELOG.md` | Record of design changes, in the format below. |
| `.gitignore` | Exclusion rules for temporary and application-specific working files. |
| `.gitattributes` | File type handling. |
| `docs/repository-structure.md` | Repository-specific directory structure. |

Contribution guidelines, code of conduct, and issue and pull request templates are provided organization-wide by the [`.github` repository](https://github.com/KILOZED/.github) and are not duplicated unless a repository needs its own.

## Naming

- Directories and documentation files use lowercase kebab-case. Conventional root files, such as `README.md`, `LICENSE`, and `CHANGELOG.md`, are exceptions.
- Native CAD and EDA files follow the naming restrictions of their tools where these conflict with this convention.
- Exported files use the part number in lowercase and keep that name across revisions, for example `kz-00003.stl`. The revision is identified by the Git tag.
- Gerber, drill, and Gerber job files keep the names KiCad derives from the project name, because the job file references the other files by name.
- Files distributed outside the repository add the revision, for example `kz-00003-b.stl`.
- Print-ready files, oriented for printing and including removable support features such as support fins, add `-print`, for example `kz-00004-print.3mf` and, when distributed, `kz-00004-b-print.3mf`. They represent the same part and revision as the plain geometry.
- FreeCAD source models are named after the part number, for example `kz-00004.FCStd`.

## Organization

- Product-specific designs are organized by product, then by design, for example `models/classic/case/` in `mechanical`.
- Product-independent designs, such as expansion boards, are organized by design.
- Each design contains format directories separating native source files from exported files.

| Directory | Content |
| --- | --- |
| `freecad/` | FreeCAD source models. |
| `kicad/` | KiCad project, including project-specific symbol, footprint, and 3D model libraries. |
| `step/` | STEP solid models. |
| `stl/` | STL models for additive manufacturing. |
| `3mf/` | 3MF models. Print-ready 3MF files are slicer projects including recommended print settings. |
| `fabrication/` | PCB fabrication and assembly outputs: Gerber, drill, and placement files, and any manufacturer-specific BOM derived from `bom/`. |
| `pdf/` | Schematics, drawings, and documents in PDF. |
| `bom/` | Bills of materials of PCBAs, assemblies, kits, and products, as defined in [Bills of Materials](bills-of-materials.md). |

Format directories are created only when they contain files.

## Source and Exported Files

- Native source files are the design authority. Exported files are generated from the source in the same commit and committed alongside it.
- Exported files are regenerated whenever the source changes. A tagged revision must contain exports that match its source.
- Units are millimeters.
- STL files are exported in binary format.
- Print-ready files are part of the revision. Any change to them, including support features only, requires a new revision.
- Recommended print settings are also documented as text in `docs/manufacturing/`, so that they can be applied in any slicer.

## Mechanical Source Models

- FreeCAD models are the design authority for KILOZED mechanical designs. The FreeCAD version used is stated in the repository `README.md`.
- Designs originally developed in proprietary CAD are recreated as parametric FreeCAD models. Proprietary CAD files are not published.
- Before a recreated model becomes the design authority, it is verified against a reference STEP export of the original design:
  - Overall dimensions agree within 0.05 mm.
  - Volume agrees within 0.1 %.
  - A boolean comparison of the two solids shows no unintended differences.
- The verification is recorded in the repository `CHANGELOG.md`.
- Until a part's FreeCAD model is verified, its development exports may be derived from the reference STEP export.
- The first released revision of a recreated part requires a verified FreeCAD source model. Designs created in FreeCAD need no reference verification. All subsequent changes are made in the FreeCAD model.
- Every part's first released revision also requires a test print of its published files and a fit check with the parts it mates with. A print of the original design or of an earlier version does not count. The test print is recorded in the repository `CHANGELOG.md`.

## Electronic Designs

- KiCad projects are self-contained: project-specific libraries are stored within the project with relative paths, so the project opens without external libraries.
- The KiCad version used is stated in the repository `README.md`.
- Fabrication outputs are generated from the KiCad project and stored in `fabrication/`.
- Every KiCad project uses the `IPN`, `Manufacturer`, and `MPN` symbol fields, and exports its PCBA bill of materials to `bom/`, as defined in [Bills of Materials](bills-of-materials.md).
- The first released revision of a PCB, and of each PCBA, requires a test build: a board made from the published fabrication files, assembled from the published bill of materials, tested for its function in the product, and fit-checked with the parts it mates with, such as its enclosure and cables.
  - A board made from earlier fabrication files counts only if its copper, solder mask, drill, and board outline files are identical to the published ones. Only silkscreen differences are allowed.
  - Each PCBA is tested as fitted, so differently populated PCBAs of the same PCB each need their own test build. The test build of any one of them also counts for the PCB.
  - The test build is recorded in the repository `CHANGELOG.md`, stating the boards and fabrication files used.
- Items that KILOZED supplies assembled or programmed have a production test, documented in the design repository as defined in [Production Testing](production-testing.md). So do purchased items that need an [incoming inspection](production-testing.md#incoming-inspection).

## Documents

- A document's source, including its text and the photographs and pictures it uses, is stored in `docs/`, in a directory named after the document, for example `docs/assembly-guide/`.
- The script that builds it is stored in `tools/`.
- The PDF is exported to `pdf/`, named after the part number, for example `pdf/kz-00029.pdf`, and committed with its source like any other export.
- Pictures that the build renders from models or designs in the same commit are intermediate files and need not be committed.
- The list of a kit's contents in an assembly guide is generated from the kit's bill of materials in the same commit, so that the two cannot disagree.
- PDFs are reduced in size before they are committed, without making their pictures hard to read.
- Each released revision's PDF is also published with the tag's GitHub release, named with the part number and revision, for example `kz-00029-a.pdf`.
- The first released revision of a document requires a test build: an item built from the published bill of materials by following only the published document. The test build is recorded in the repository `CHANGELOG.md`.
- The first released revision of a translation requires a review against the revision it translates, by a reader fluent in its language. The review is recorded in the repository `CHANGELOG.md`.

## Third-Party Files

Third-party files, such as manufacturer models of purchased parts, are committed only when their license permits redistribution. The same applies to pictures rendered from them and published in documents. Otherwise they are referenced by manufacturer, manufacturer part number, and source URL.

## Large Files

Git LFS is not used. Files larger than 50 MB require agreement before they are committed.

## Revisions and Releases

Revisions are tagged as defined in the [Revision Policy](revision-policy.md). Each tag applies to the repository that is the design authority for the item.

## Changelog Format

`CHANGELOG.md` follows the [Keep a Changelog](https://keepachangelog.com/) format. Unreleased changes are collected under `Unreleased`. Each released revision receives a section named after its tag, for example `kz-00003-b`.

## Copyright Notice

Each `README.md` includes:

```text
Copyright 2026 Code Surfer LLC and KILOZED contributors.
```

## Related Documentation

- [Part Numbering](part-numbering.md)
- [Revision Policy](revision-policy.md)
- [Configuration Manifests](configuration-manifests.md)
- [Bills of Materials](bills-of-materials.md)
- [Production Testing](production-testing.md)
