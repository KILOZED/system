# Production Testing

## Purpose

This document defines how every unit that KILOZED supplies assembled or programmed is tested before it is packed.

Production tests are made on every unit supplied. They differ from the test build defined in [Design Repository Conventions](design-repository-conventions.md#electronic-designs), which is made once to verify a design before its first released revision.

## Scope

| Supplied as | Test |
| --- | --- |
| PCBA, assembly, or product | Every unit is tested for its function before it is packed. |
| Programmed part, alone or in a kit | Every unit is checked after programming, as defined in [Programmed Parts](#programmed-parts). |
| Purchased item, or a loose component in a kit | Not tested individually. |

A unit is not supplied until it has passed its test.

## Test Procedures

The design repository of each tested item documents its production test in `docs/production-testing.md`:

- The equipment needed, including any reference units.
- The steps of the test.
- The pass criteria.

The inventory records the result of each unit's test: whether it passed, the date, and who tested it. For a programmed part, it also records the firmware revision programmed.

## Reference Units

A board that hosts a module supplied separately, such as the ZX-Wespi carrier and its ESP32 module, is tested with a reference unit when it is supplied without the module. The reference unit is fitted for the test and removed afterwards.

- A reference unit is a unit of the numbered item that has passed its own production test.
- Reference units are labelled as test equipment, kept on the test bench, and never supplied.
- A board supplied with its module is tested with that module fitted, not with a reference unit.

## Programmed Parts

- Every programmed part is checked after programming: it starts and runs its firmware in a reference unit of the board it is made for.
- A programmed part supplied fitted in an assembly is tested with the assembly. That test also counts as the programmed part's check.
- Every programmed part is supplied with the firmware information defined in [Part Numbering](part-numbering.md#firmware-and-programmed-parts).

## Related Documentation

- [Part Numbering](part-numbering.md)
- [Revision Policy](revision-policy.md)
- [Bills of Materials](bills-of-materials.md)
- [Design Repository Conventions](design-repository-conventions.md)
