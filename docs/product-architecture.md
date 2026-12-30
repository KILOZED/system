# Product Architecture

## Purpose

This document defines the product family, subsystem boundaries, design ownership, and system integration architecture of KILOZED, an open-source hardware reimagining of the Sinclair ZX81 and Timex Sinclair 1000 (TS-1000).

## Product Family

| Commercial Name | Internal Designation | Configuration Identifier | Development Status |
|---|---|---|---|
| KILOZED | Classic | `classic` | Active development |
| KILOZED-E | Enhanced | `enhanced` | Planned |

### Classic

Classic preserves the original ZX81 / TS-1000 keyboard layout while incorporating modern mechanical and electronic design and manufacturing techniques.

### Enhanced

Enhanced extends the original concept with a larger enclosure and expanded keyboard layout, including a conventional space bar, an enlarged Enter key, dual Shift keys, and potentially dedicated function keys. Detailed design requirements remain to be established.

Classic and Enhanced are distinct product configurations, not successive revisions of the same product. Each maintains its own engineering baseline, compatibility requirements, and release history.

### Design Scope

KILOZED keeps its current design. Its revisions correct defects and improve fit, printing, and assembly; they do not add features.

New features, such as support for the ZXpand or other expansion devices, are considered for KILOZED-E. Suggestions for them are collected in [Ideas for KILOZED-E](https://github.com/KILOZED/mechanical/issues/8) as input to its design requirements.

The ZXpand cannot be fitted directly to KILOZED: the shape of the case and the position of the VGA port do not allow it. A bus extender card, now a prototype, will connect the ZXpand and other expansion devices outside the case, with KILOZED and the ZX-Wespi carrier unchanged. It will be published as open-source hardware, so that anyone can reach the expansion bus to experiment with accessories and new designs. Whether KILOZED-E accepts the ZXpand or provides its functions internally has not been decided.

## Design Repositories

| Repository | Design Responsibility |
|---|---|
| `system` | Product architecture, system integration, engineering standards, product configurations, and system-level releases. |
| `mechanical` | KILOZED-specific enclosure components, keyboard bezels, mechanical assemblies, and manufacturing models. |
| `keyboard` | Keyboard PCB designs, electrical interconnections, keyboard assembly documentation, and compatibility specifications. |
| `zx-wespi-carrier` | Carrier board for the ZX-Wespi video module, and associated documentation. |
| `sram` | SRAM expansion board designs and associated documentation. |
| `zx-iot-video` | Firmware revisions of the ZX-Wespi video module supplied by KILOZED. A fork of the ZX Team's repository. |

The `system` repository is the system-level design authority. Each component or subsystem repository is the design authority for the designs it maintains.

The `.github`, `landing-page`, and `zeddy-font` repositories support the organization, the website, and the project typeface respectively and are outside the hardware configuration baseline. Lettering on KILOZED parts, such as the badge, uses the glyph data of the Zeddy font maintained in `zeddy-font`.

## Subsystem Boundaries

### Mechanical

The mechanical repository maintains the monobody case, keyboard bezel, top hatch, badge, and associated mechanical assemblies. Product-specific designs are maintained separately where required; common designs are maintained once and referenced by each compatible product configuration.

### Keyboard

The keyboard is an electromechanical subsystem comprising the PCB, key switches, keycaps, switch mounting structure, and electrical interconnections.

The KILOZED-specific keyboard bezel belongs to the mechanical repository because it forms an integral interface with the enclosure. It is nevertheless a constituent component of the keyboard assembly and may be referenced by the keyboard assembly bill of materials.

Keyboard PCB designs are intended to be usable independently of the KILOZED enclosure. Standalone switch plates developed independently of the enclosure may be maintained in the keyboard repository.

### Electronic Expansion Subsystems

The ZX-Wespi carrier and SRAM expansion designs are independently maintained subsystems. Their inclusion and compatibility are defined by the applicable product configuration.

### External Assemblies and Purchased Components

Original ZX81 and TS-1000 motherboards, purchased switches, keycaps, fasteners, threaded inserts, and other externally sourced items are identified in the applicable bills of materials. Their inclusion does not imply KILOZED design ownership.

## Interface Management

Interfaces between components and subsystems shall be documented to support independent development and controlled integration.

| Interface | Principal Controlled Characteristics |
|---|---|
| Case / Keyboard Bezel | Opening dimensions, mating geometry, mounting locations, and retention. |
| Keyboard Bezel / Keyboard PCB | PCB outline, switch center coordinates, mounting provisions, and clearances. |
| Keyboard Bezel / Key Switches | Switch cutout geometry, plate thickness, and retention tolerances. |
| Keyboard / Motherboard | Connector pinout, electrical characteristics, and keyboard matrix compatibility. |
| Case / Top Hatch / Badge | Mating geometry, retention, and clearances. |
| Case / Motherboard / Expansion Assemblies | Mounting geometry, physical envelopes, access, and clearances. |
| Expansion Subsystems / Host Electronics | Electrical interfaces, connector definitions, and compatibility requirements. |

System-level interface specifications are maintained in `system/docs/interfaces/`. Detailed design requirements may reside in the responsible design repository and be referenced by the system-level specification.

## System Integration

The system repository integrates independently maintained design repositories through YAML configuration manifests. Each manifest identifies the numbered items and exact revisions comprising a product configuration. Design repositories are not included as Git submodules.

The configuration manifests are maintained under `configurations/`:

- `classic.yaml` — KILOZED product configuration.
- `enhanced.yaml` — KILOZED-E product configuration.

Each revision is established by an immutable Git tag in the responsible design repository. A configuration manifest therefore identifies the exact source and exported files of every item in a product configuration. See [Configuration Manifests](configuration-manifests.md).

Subsystem repositories remain independently accessible and usable. Authoritative design files shall not be duplicated between repositories merely to represent assembly membership.

## Component Identity and Product Baselines

- Engineering part numbers shall be unique across the product family and independent of repository location.
- Shared components retain their engineering identity across compatible product configurations.
- Distinct, non-interchangeable product-specific designs receive separate engineering identities.
- Component revisions are independent of product release versions.
- Each product release identifies a reproducible set of compatible component designs and revisions.

Detailed part numbering, revision, and release policies are established separately.

## Architectural Status

Classic is the current development configuration. Enhanced is planned; its detailed geometry, keyboard implementation, and compatibility with existing components have not yet been established.

Shared components shall be identified through verified interface compatibility rather than assumed commonality. Classic and Enhanced share no mechanical components.

## Related Documentation

- [Repository Structure](repository-structure.md)
- [Part Numbering](part-numbering.md)
- [Revision Policy](revision-policy.md)
- [Configuration Manifests](configuration-manifests.md)
- [Design Repository Conventions](design-repository-conventions.md)
- [Project License](../LICENSE)
