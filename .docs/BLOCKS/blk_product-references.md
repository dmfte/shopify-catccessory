# blk_product-references

## Purpose

Product cards from a list of products in a metafield.

## Settings

| id | type | default | label |
|---|---|---|---|
| `heading` | text | `Pairs well with` | Heading |
| `heading_level` | select: `h2`, `h3`, `h4`, `h5`, `h6` | `h2` | Heading level |
| `resource` | select: `product`, `collection`, `article` | `product` | Resource |
| `metafield` | text | `custom.pairs_with` | Metafield |
| `limit` | range 1–12 step 1 | `4` | Maximum entries |
| `columns` | range 1–6 step 1 | `4` | Columns |
| `gap` | range 0–60 step 2 px | `24` | Gap between items |
| `columns_mobile` | range 1–2 step 1 | `2` | Columns (mobile) |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- A real list. Cards follow `blk_product-card` semantics.

## Nesting

One static `blk_product-card`.

## Notes

- One static `blk_product-card` styles every card.
- Skips the current product. Renders nothing, heading included, when empty.
