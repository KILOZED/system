# Repository Structure

## Purpose

This document defines the intended directory structure and organizational conventions for the KILOZED system repository. This repository serves as the system-level design authority for the KILOZED product family, coordinating independently maintained design repositories, engineering standards, product configurations, and releases.

## Directory Structure

```text
system/
├── .github/
│   └── workflows/
│       └── validate.yml
├── bom/
│   └── kz-NNNNN.csv
├── configurations/
│   ├── classic.yaml
│   └── enhanced.yaml
├── docs/
│   ├── interfaces/
│   ├── bills-of-materials.md
│   ├── configuration-manifests.md
│   ├── design-repository-conventions.md
│   ├── part-numbering.md
│   ├── product-architecture.md
│   ├── production-testing.md
│   ├── release-process.md
│   ├── repository-structure.md
│   └── revision-policy.md
├── images/
├── parts/
│   └── kz-NNNNN.yaml
├── scripts/
│   └── validate.py
├── .gitignore
├── CHANGELOG.md
├── LICENSE
└── README.md
```

The structure represents the intended organization of the repository, not necessarily its current contents.

## Design Repositories

Component designs are maintained in independent design repositories within the KILOZED GitHub organization. They are referenced through configuration manifests and revision tags, not included as Git submodules. See [Configuration Manifests](configuration-manifests.md).

| Repository | Description |
|---|---|
| `KILOZED/mechanical` | Mechanical CAD designs and additive manufacturing models. |
| `KILOZED/keyboard` | Keyboard subsystem designs, electrical interconnections, and assembly documentation. |
| `KILOZED/zx-wespi-carrier` | Carrier board for the ZX-Wespi video module. |
| `KILOZED/sram` | SRAM expansion board designs. |

Authoritative component design files remain in their originating repositories.

## Firmware Repositories

Firmware developed by others is maintained in a KILOZED fork of its upstream repository, as defined in [Part Numbering](part-numbering.md#firmware-and-programmed-parts). A fork is the design authority for the firmware revisions KILOZED supplies.

| Repository | Upstream | Description |
|---|---|---|
| `KILOZED/zx-iot-video` | [`holmatic/zx-iot-video`](https://github.com/holmatic/zx-iot-video) | Firmware of the ZX-Wespi video module, by the ZX Team. |

- The fork keeps the upstream content unchanged. KILOZED adds only revision tags and their GitHub releases, as defined in the [Revision Policy](revision-policy.md#firmware).
- The fork keeps the upstream license and README, and is not subject to the [Design Repository Conventions](design-repository-conventions.md).
- Issues are disabled on the fork, so that questions about the firmware go to its authors.

## Supporting Repositories

Supporting repositories are outside the hardware configuration baseline. They do not receive part numbers and are not referenced by configuration manifests.

| Repository | Description | License |
|---|---|---|
| `KILOZED/.github` | Organization profile and shared community files. | — |
| `KILOZED/esp32-tool` | Web pages that test ESP32 boards and flash them with the ZX-Wespi video firmware. | MIT |
| `KILOZED/landing-page` | Project website. Private. | — |
| `KILOZED/zeddy-font` | Zeddy, a pixel-exact font based on the ZX81 character set. Source of the glyph data for lettering on KILOZED parts. | SIL OFL 1.1 (fonts and glyph data), MIT (scripts) |

## Product Configurations

The `configurations/` directory contains machine-readable YAML manifests defining product configurations, component selections, and engineering revisions.

| File | Description |
|---|---|
| `classic.yaml` | KILOZED (Classic) product configuration. |
| `enhanced.yaml` | KILOZED-E (Enhanced) product configuration. Created when Enhanced designs exist. |

Configuration identifiers are defined in [Product Architecture](product-architecture.md). Shared components may be referenced by multiple configurations without duplicating their design files.

## Supporting Directories

| Directory | Description |
|---|---|
| `bom/` | Bills of materials of products and kits whose design authority is the system repository. See [Bills of Materials](bills-of-materials.md). |
| `docs/` | System-level engineering documentation and project-wide standards. |
| `docs/interfaces/` | Interface specifications governing compatibility between subsystems. |
| `images/` | System-level photographs, diagrams, and illustrations. |
| `parts/` | Part registry: one YAML record per engineering part number. See [Part Numbering](part-numbering.md). |
| `scripts/` | Repository tooling, including validation of the part registry, configuration manifests, and bills of materials. |
| `.github/workflows/` | Automated validation on every push and pull request. |

## Engineering Documentation

| File | Description |
|---|---|
| `configuration-manifests.md` | Product configuration manifest format and rules. |
| `design-repository-conventions.md` | Conventions common to all design repositories. |
| `part-numbering.md` | Project-wide engineering part numbering conventions. |
| `product-architecture.md` | Product family, subsystem boundaries, and design ownership. |
| `production-testing.md` | Testing of every unit supplied assembled or programmed, and incoming inspection of purchased items. |
| `release-process.md` | Procedures for establishing and publishing system-level releases. Planned. |
| `repository-structure.md` | Repository organization and directory conventions. |
| `revision-policy.md` | Engineering revision and product release identification. |

## Repository Configuration and Documentation Files

| File | Description |
|---|---|
| `.gitignore` | Repository-specific Git exclusion rules. |
| `CHANGELOG.md` | System-level release and change history. |
| `LICENSE` | Complete CERN-OHL-S-2.0 license text. |
| `README.md` | Repository overview and documentation navigation. |

## Organizational Conventions

- Use lowercase, hyphen-separated directory and engineering documentation filenames.
- Retain conventional filenames for standard repository files, such as `README.md`, `LICENSE`, and `CHANGELOG.md`.
- Maintain authoritative component designs in their respective design repositories rather than duplicating them in the system repository.
- Use product configuration manifests and revision tags to identify the exact items and revisions of each product configuration.
- Maintain project-wide engineering standards and cross-subsystem interface specifications in the system repository.
- Use Git history and release tags to preserve historical system configurations.
- Create directories and files as needed rather than maintaining empty placeholders.
- Update this document whenever the repository structure or organizational conventions change.
