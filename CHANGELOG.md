# Changelog

All notable changes to the KILOZED system repository are documented in this file. The format follows [Keep a Changelog](https://keepachangelog.com/). Product releases receive sections named after their release tags, for example `classic-v1.0`.

## Unreleased

### Added

- Product architecture, part numbering, revision policy, configuration manifest, and design repository convention documents.
- Part registry with initial KILOZED Classic part numbers `KZ-00001` to `KZ-00006`.
- KILOZED Classic configuration manifest.
- Validation script and workflow for the part registry and configuration manifests.
- `zeddy-font` listed as a supporting repository and as the source of lettering on KILOZED parts.
- Test print and fit check required for a part's first released revision.
- Test build required for the first released revision of a PCB and of each PCBA.
- Bills of materials: one CSV format, as exported by KiCad, for PCBAs, assemblies, kits, and products, with validation for the system and design repositories.
- KiCad symbol fields `IPN`, `Manufacturer`, and `MPN`, and the command that exports a PCBA bill of materials.
- Every item that is picked, packed, or fitted by hand receives a part number, including electronic components.
- Commercial SKU scheme (`KZS-NNNNN`), maintained outside this repository and referencing one numbered item each.
- Part numbers `KZ-00007` to `KZ-00021` for the ZX-Wespi carrier board and its components.
- Items cut from longer stock, such as pin headers, are numbered by the length fitted.
- `firmware` category. A programmed part is an assembly of its blank device and its firmware, whose bill of materials states the firmware revision. Firmware developed by others is maintained in a KILOZED fork of its upstream repository, and every programmed part is supplied with its firmware's name, revision, license, and source link.
- Production testing: every unit supplied assembled is tested before it is packed, boards supplied without their module are tested with a reference unit, and every programmed part is checked after programming.
- `zx-iot-video`, KILOZED's fork of the ZX Team's ZX-Wespi firmware, as the design authority for the firmware revisions KILOZED supplies.
- Part numbers `KZ-00022`, the ZX-Wespi video firmware, and `KZ-00023`, the ZX-Wespi carrier kit without an ESP32 module.
- Part numbers `KZ-00024` to `KZ-00028` for the ESP32 offers of the ZX-Wespi carrier: the blank ESP32 development board, the flashed module, the kits with an unflashed and a flashed module, and the assembled carrier with a flashed module.
- `document` category for documents supplied with an item, such as assembly guides and user manuals. Each language is a separate part number, and every page carries the part number, revision, and date. A document's source and PDF are kept in its design repository, and its first released revision requires a test build that follows only the document. Engineering records such as bills of materials remain part of their item's revision.
- A kit's list of contents is a page of its assembly guide, generated from the kit's bill of materials.
- A programmed part's label states the firmware revision and links to its firmware information. The firmware's name, license, and source link are given in the user manual.
- Part number `KZ-00029`, the English assembly guide of the ZX-Wespi carrier kits.
- Design scope in the product architecture: KILOZED keeps its current design, new features such as ZXpand support are considered for KILOZED-E and collected in the pinned [Ideas for KILOZED-E](https://github.com/KILOZED/mechanical/issues/8) issue, and the ZXpand cannot be fitted to KILOZED.
- Incoming inspection: every unit of a purchased item that can have hidden faults, such as an ESP32 development board, is inspected on receipt and enters available stock only after it passes.
- `esp32-tool` listed as a supporting repository.
- Part numbers `KZ-00031` to `KZ-00039` for the interface cable of the ZX-Wespi carrier, its components, the two motherboard headers, and the assembled carrier supplied with the cable. The kits and assembled carriers include the cable and the headers. `KZ-00030` is reserved for the feet.
- Part number `KZ-00030`, the rubber feet of the case, cut from self-adhesive strip.
- Part number `KZ-00040`, the threaded inserts of the keyboard bezel.
- Part number `KZ-00041`, the screws that hold the keyboard and its bezel to the case.
- A part number can be reserved for an item that is not registered yet.

### Changed

- `KZ-00024` lists the 5-pack of its approved source, AITRIP `15363`, and notes that boards sold under this part number can differ.
- The enhanced product is spelled KILOZED-E, with a hyphen.
- Design scope: the ZXpand cannot be fitted directly to KILOZED, and a bus extender card that connects it and other expansion devices outside the case will be published as open-source hardware.
- Kits name the repository that holds their bill of materials.
- `KZ-00008` is described as the assembled carrier, with a note that kits list it as a phantom line and contain its components loose. The carrier kits, `KZ-00023`, `KZ-00026`, and `KZ-00027`, are described as its components supplied loose, and each states that both R1 resistors are in every kit.
- The `zx-wespi` design repository is named `zx-wespi-carrier`, as it holds a carrier board for the ZX-Wespi module.

### Fixed

- `KZ-00011` requires a socket at least 8.43 mm tall, so that the fitted ZX-Wespi module, which rests on top of `KZ-00012`, is fully seated in its sockets. Its approved source is the Sullins `PPPC151LFBN-RC`; the low-profile Oupiin `2042-1X15G00SA`, 5.70 mm tall, is no longer approved.
- `KZ-00009` is limited to 10.9 mm in height, mounted upright, so that it fits beneath the fitted ZX-Wespi module. Its pitch, not its diameter, constrains the part.
