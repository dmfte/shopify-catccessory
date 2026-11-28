# blk_flex-row

## Purpose

Horizontal flex container with optional stacking on mobile.

## Settings

| id | type | default | label |
|---|---|---|---|
| `html_tag` | select: `div`, `section`, `article`, `header`, `nav`, `ul`, `li` | `div` | HTML tag |
| `aria_label` | text |  | Accessible name |
| `anchor_id` | text |  | ID |
| `anchor_offset` | number | `0` | Offset |
| `gap` | range 0–100 step 2 px | `0` | Gap between items |
| `horizontal_alignment` | select: `left`, `center`, `right`, `space_between` | `left` | Horizontal alignment |
| `vertical_alignment` | select: `top`, `middle`, `bottom`, `stretch` | `stretch` | Vertical alignment |
| `wrap` | checkbox | `false` | Allow items to wrap |
| `width` | select: `fill`, `fit`, `custom` | `fill` | Width |
| `custom_width` | text | `100%` | Custom width |
| `max_width` | text |  | Max width |
| `min_width` | text |  | Min width |
| `min_height` | range 0–800 step 20 px | `0` | Minimum height |
| `stack_mobile` | checkbox | `true` | Stack vertically on mobile (mobile) |
| `reverse_mobile` | checkbox | `false` | Reverse item order on mobile (mobile) |
| `gap_mobile` | range 0–100 step 2 px | `0` | Gap between items (mobile) |
| `horizontal_alignment_mobile` | select: `left`, `center`, `right`, `space_between` | `left` | Horizontal alignment (mobile) |
| `vertical_alignment_mobile` | select: `top`, `middle`, `bottom`, `space_between` | `top` | Vertical alignment (mobile) |
| `width_mobile` | select: `default`, `fill`, `fit`, `custom` | `default` | Width (mobile) |
| `custom_width_mobile` | text |  | Custom width (mobile) |
| `max_width_mobile` | text |  | Max width (mobile) |
| `min_width_mobile` | text |  | Min width (mobile) |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Same semantics settings as `blk_flex-col`.
- `reverse_mobile` changes the visual order only. Do not use it when order carries meaning.

## Nesting

Accepts every block. Keep the named list identical to `blk_flex-col`.

## Notes

- Schema has `"tag": null`, like `blk_flex-col`.
- When stacked, mobile alignment axes swap: "Space between" behaves as stretch.
- Ships the "Image and text split" preset.
