# blk_flex-col

## Purpose

Vertical flex container; stacks its children. The layout primitive for most sections.

## Settings

| id | type | default | label |
|---|---|---|---|
| `html_tag` | select: `div`, `section`, `article`, `header`, `nav`, `ul`, `li` | `div` | HTML tag |
| `aria_label` | text |  | Accessible name |
| `anchor_id` | text |  | ID |
| `anchor_offset` | number | `0` | Offset |
| `gap` | range 0–100 step 2 px | `0` | Gap between items |
| `horizontal_alignment` | select: `left`, `center`, `right`, `stretch` | `stretch` | Horizontal alignment |
| `vertical_alignment` | select: `top`, `middle`, `bottom`, `space_between` | `top` | Vertical alignment |
| `wrap` | checkbox | `false` | Allow items to wrap |
| `width` | select: `fill`, `fit`, `custom` | `fill` | Width |
| `custom_width` | text | `100%` | Custom width |
| `max_width` | text |  | Max width |
| `min_width` | text |  | Min width |
| `min_height` | range 0–800 step 20 px | `0` | Minimum height |
| `gap_mobile` | range 0–100 step 2 px | `0` | Gap between items (mobile) |
| `horizontal_alignment_mobile` | select: `left`, `center`, `right`, `stretch` | `stretch` | Horizontal alignment (mobile) |
| `vertical_alignment_mobile` | select: `top`, `middle`, `bottom`, `space_between` | `top` | Vertical alignment (mobile) |
| `width_mobile` | select: `default`, `fill`, `fit`, `custom` | `default` | Width (mobile) |
| `custom_width_mobile` | text |  | Custom width (mobile) |
| `max_width_mobile` | text |  | Max width (mobile) |
| `min_width_mobile` | text |  | Min width (mobile) |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- `html_tag` picks the element. Use `section` or `nav` with a name, `article` for self-contained items.
- `ul` gets `role="list"` (Safari drops list semantics without bullets). Its children must be containers set to `li`.
- `aria_label` is ignored on `li` and `header`. On a `div` it adds `role="group"`.
- DOM order is reading and focus order.
- No focusable parts of its own.

## Nesting

Accepts every block (`@theme`, `@app`). The named list is the picker's recommendations and the source of truth for `blk_flex-row`.

## Notes

- Schema has `"tag": null`: the block renders its own root with Shopify's usual id.
- `wrap` lets items move to a new line. In a column it only matters when the height is limited.
- Plain numbers in width fields are treated as %.
- `anchor_id` renders a hidden target for in-page links; `anchor_offset` compensates a sticky header.
