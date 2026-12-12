# Repository Structure

## Purpose

This document defines the intended directory structure and organizational conventions for the KILOZED system repository. This repository serves as the system-level design authority for the KILOZED product family, coordinating independently maintained design repositories, engineering standards, product configurations, and releases.

## Directory Structure

```text
system/
├── mechanical/
├── keyboard/
├── zx-wespi/
├── sram/
├── configurations/
│   ├── classic.yaml
│   └── enhanced.yaml
├── docs/
│   ├── interfaces/
│   ├── repository-structure.md
│   ├── product-architecture.md
│   ├── part-numbering.md
│   ├── revision-policy.md
│   └── release-process.md
├── images/
├── parts/
│   └── kz-NNNNN.yaml
├── .gitmodules
├── .gitignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

The structure represents the intended organization of the repository, not necessarily its current contents.

## Design Repositories

The following directories are intended to be Git submodules referencing independently maintained design repositories within the KILOZED GitHub organization.

| Directory | Repository | Description |
|---|---|---|
| `mechanical/` | `KILOZED/mechanical` | Mechanical CAD designs and additive manufacturing models. |
| `keyboard/` | `KILOZED/keyboard` | Keyboard subsystem designs, electrical interconnections, and assembly documentation. |
| `zx-wespi/` | `KILOZED/zx-wespi` | ZX-Wespi carrier board designs. |
| `sram/` | `KILOZED/sram` | SRAM expansion board designs. |

Each submodule references a specific commit in its respective repository. Authoritative component design files remain in their originating repositories.

## Product Configurations

The `configurations/` directory contains machine-readable YAML manifests defining product configurations, component selections, and engineering revisions.

| File | Description |
|---|---|
| `classic.yaml` | KILOZED (Classic) product configuration. |
| `enhanced.yaml` | KILOZED E (Enhanced) product configuration. Planned. |

Configuration identifiers are defined in [Product Architecture](product-architecture.md). Shared components may be referenced by multiple configurations without duplicating their design files.

## Supporting Directories

| Directory | Description |
|---|---|
| `docs/` | System-level engineering documentation and project-wide standards. |
| `docs/interfaces/` | Interface specifications governing compatibility between subsystems. |
| `images/` | System-level photographs, diagrams, and illustrations. |
| `parts/` | Part registry: one YAML record per engineering part number. See [Part Numbering](part-numbering.md). |

## Engineering Documentation

| File | Description |
|---|---|
| `repository-structure.md` | Repository organization and directory conventions. |
| `product-architecture.md` | Product family, subsystem boundaries, and design ownership. |
| `part-numbering.md` | Project-wide engineering part numbering conventions. |
| `revision-policy.md` | Engineering revision and configuration management conventions. |
| `release-process.md` | Procedures for establishing and publishing system-level releases. |

## Repository Configuration and Documentation Files

| File | Description |
|---|---|
| `.gitmodules` | Git submodule repository URLs and local paths. |
| `.gitignore` | Repository-specific Git exclusion rules. |
| `CHANGELOG.md` | System-level release and change history. |
| `CONTRIBUTING.md` | Contribution guidelines. |
| `LICENSE` | Complete CERN-OHL-S-2.0 license text. |
| `README.md` | Repository overview and documentation navigation. |

## Organizational Conventions

- Use lowercase, hyphen-separated directory and engineering documentation filenames.
- Retain conventional filenames for standard repository files, such as `README.md`, `LICENSE`, and `CHANGELOG.md`.
- Maintain authoritative component designs in their respective design repositories rather than duplicating them in the system repository.
- Use Git submodule commit references to identify exact subsystem repository states.
- Use product configuration manifests to identify the components and revisions applicable to each product configuration.
- Maintain project-wide engineering standards and cross-subsystem interface specifications in the system repository.
- Use Git history and release tags to preserve historical system configurations.
- Create directories and files as needed rather than maintaining empty placeholders.
- Update this document whenever the repository structure or organizational conventions change.
