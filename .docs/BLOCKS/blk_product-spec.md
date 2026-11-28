# blk_product-spec

## Purpose

One row of `blk_product-specs`.

## Settings

| id | type | default | label |
|---|---|---|---|
| `label` | text | `Label` | Label |
| `metafield` | text |  | Metafield |
| `source` | select: `product`, `variant` | `product` | Source |
| `suffix` | text |  | Text after |
| `icon` | select: `none`, `check`, `mail`, `pin`, `clock`, `phone`, `truck`, `return`, `leaf`, `heart`, `star`, `paw`, `arrow-right`, `instagram`, `youtube`, `facebook` | `none` | Icon |

## Accessibility

- `dt` and `dd` in the group a `dl` allows.

## Nesting

Inside `blk_product-specs` only.

## Notes

- Schema has `"tag": null`.
- Rendered by type; materials link to their metaobject page when they have one.
