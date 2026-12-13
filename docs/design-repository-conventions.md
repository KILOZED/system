# Design Repository Conventions

## Purpose

This document defines conventions common to all KILOZED design repositories: `mechanical`, `keyboard`, `zx-wespi`, and `sram`. Each repository documents its specific structure in `docs/repository-structure.md`.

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
- Files distributed outside the repository add the revision, for example `kz-00003-b.stl`.

## Organization

- Product-specific designs are organized by product, then by design, for example `models/classic/case/` in `mechanical`.
- Product-independent designs, such as expansion boards, are organized by design.
- Each design contains format directories separating native source files from exported files.

| Directory | Content |
| --- | --- |
| `creo/` | Native Pro/ENGINEER / Creo source files. |
| `freecad/` | Independently maintained FreeCAD models. |
| `kicad/` | KiCad project, including project-specific symbol, footprint, and 3D model libraries. |
| `step/` | STEP solid models. |
| `stl/` | STL models for additive manufacturing. |
| `3mf/` | 3MF models, including recommended print settings where applicable. |
| `fabrication/` | PCB fabrication and assembly outputs: Gerber, drill, bill of materials, and placement files. |
| `pdf/` | Schematics and drawings in PDF. |

Format directories are created only when they contain files.

## Source and Exported Files

- Native source files are the design authority. Exported files are generated from the source in the same commit and committed alongside it.
- Exported files are regenerated whenever the source changes. A tagged revision must contain exports that match its source.
- Units are millimeters.
- STL files are exported in binary format.

## Electronic Designs

- KiCad projects are self-contained: project-specific libraries are stored within the project with relative paths, so the project opens without external libraries.
- The KiCad version used is stated in the repository `README.md`.
- Fabrication outputs are generated from the KiCad project and stored in `fabrication/`.

## Third-Party Files

Third-party files, such as manufacturer models of purchased parts, are committed only when their license permits redistribution. Otherwise they are referenced by manufacturer, manufacturer part number, and source URL.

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
