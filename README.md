# KILOZED System

System architecture, engineering standards, subsystem integration, and product configuration management for KILOZED — an open-source hardware reimagining of the Sinclair ZX81 and Timex Sinclair 1000.

## Documentation

- [Repository Structure](docs/repository-structure.md)
- [Product Architecture](docs/product-architecture.md)
- [Part Numbering](docs/part-numbering.md)
- [Revision Policy](docs/revision-policy.md)
- [Configuration Manifests](docs/configuration-manifests.md)
- [Bills of Materials](docs/bills-of-materials.md)
- [Design Repository Conventions](docs/design-repository-conventions.md)
- [Production Testing](docs/production-testing.md)

## Product Family

| Product   | Designation | Description                                            | Status             |
| --------- | ----------- | ------------------------------------------------------ | ------------------ |
| KILOZED   | Classic     | Preserves the original ZX81 / TS-1000 keyboard layout. | Active development |
| KILOZED-E | Enhanced    | Larger enclosure with an expanded keyboard layout.     | Planned            |

Classic and Enhanced are distinct products with independent engineering baselines. See [Product Architecture](docs/product-architecture.md).

## Design Repositories

| Repository                                          | Responsibility                                        | Status         |
| --------------------------------------------------- | ----------------------------------------------------- | -------------- |
| [mechanical](https://github.com/KILOZED/mechanical) | Mechanical designs and additive manufacturing models. | Established    |
| keyboard                                            | Keyboard subsystem designs.                           | Planned        |
| zx-wespi-carrier                                    | Carrier board for the ZX-Wespi video module.          | In development |
| sram                                                | SRAM expansion board designs.                         | Planned        |

The [zeddy-font](https://github.com/KILOZED/zeddy-font) repository provides Zeddy, the project's pixel-exact font based on the ZX81 character set, under the SIL Open Font License 1.1.

## System Engineering

This repository establishes project-wide engineering standards, product configurations, interface specifications, component compatibility, assembly documentation, and release management.

## License

The KILOZED hardware designs and associated documentation are licensed under the [CERN Open Hardware Licence Version 2 — Strongly Reciprocal (CERN-OHL-S v2)](LICENSE).

SPDX-License-Identifier: `CERN-OHL-S-2.0`

Copyright 2026 Code Surfer LLC and KILOZED contributors.

## Project Links

- [KILOZED GitHub Organization](https://github.com/KILOZED)
- [KILOZED Website](https://kilozed.codesurfer.dev)
