# blk_product-specs

## Purpose

Product specifications from metafields.

## Settings

| id | type | default | label |
|---|---|---|---|
| `heading` | text |  | Heading |
| `heading_level` | select: `h2`, `h3`, `h4`, `h5`, `h6` | `h2` | Heading level |
| `layout` | select: `rows`, `stacked` | `rows` | Layout |
| `show_dividers` | checkbox | `true` | Show dividers |
| `label_width` | range 20–60 step 5 % | `35` | Label width |
| `text_size` | range 12–24 step 1 px | `16` | Text size |
| `gap` | range 0–40 step 2 px | `12` | Gap between items |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- A description list (`dl`).
- The heading disappears with an empty list.

## Nesting

Accepts `blk_product-spec` only.

## Notes

- Reads the closest product: use it on product templates.
- Rows with an empty metafield are skipped.
