# Configuration Manifests

## Purpose

This document defines the product configuration manifests in `configurations/`. A manifest identifies every numbered item in a product and the exact revision of each.

## Integration Approach

Product configurations are defined by manifests alone. Design repositories are not included as Git submodules.

The manifest pins each item to a revision. Under the [Revision Policy](revision-policy.md), each revision is established by an immutable Git tag in the item's design repository, named `kz-NNNNN-R`. The design repository is recorded in the item's [part registry](part-numbering.md) record. Together, these identify the exact source and exported files of every item in a product release.

## Manifest Files

| File | Product |
| --- | --- |
| `classic.yaml` | KILOZED (Classic). |
| `enhanced.yaml` | KILOZED E (Enhanced). Created when Enhanced designs exist. |

## Format

```yaml
configuration: classic
product: KZ-00001
release: classic-v1.0
items:
  - number: KZ-00003
    revision: B
```

| Field | Required | Description |
| --- | --- | --- |
| `configuration` | Yes | Configuration identifier, as defined in [Product Architecture](product-architecture.md). Must match the filename. |
| `product` | Yes | Part number of the product's top-level item. |
| `release` | Yes | Release tag this manifest defines, or `null` before the first release. |
| `items` | Yes | Every numbered item in the product, other than the product itself. |
| `items[].number` | Yes | Part number. Must exist in the part registry. |
| `items[].revision` | For designed items | Released revision letter, or `development` for items not yet released. Omitted for purchased items. |

Comments naming each item may be added for readability. The part registry remains the authority for names.

## Rules

- Each numbered item appears once. The manifest lists the items of the product; assembly structure and quantities are defined by [bills of materials](bills-of-materials.md).
- A product release requires every designed item to have a released revision. A manifest containing `development` items cannot be released.
- The manifest at a release tag is the definitive configuration of that release. Changes between releases are recorded in `CHANGELOG.md`.
- Shared items appear in each manifest that uses them, with the same part number.
- Manifests are validated by `scripts/validate.py` together with the part registry.

## Related Documentation

- [Part Numbering](part-numbering.md)
- [Revision Policy](revision-policy.md)
- [Bills of Materials](bills-of-materials.md)
- [Product Architecture](product-architecture.md)
