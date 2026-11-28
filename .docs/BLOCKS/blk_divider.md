# blk_divider

## Purpose

Horizontal line.

## Settings

| id | type | default | label |
|---|---|---|---|
| `line_color` | select: `border`, `accent`, `text` | `border` | Line color |
| `thickness` | range 1–10 step 1 px | `1` | Thickness |
| `style` | select: `solid`, `dashed`, `dotted` | `solid` | Line style |
| `width` | text | `100%` | Width |

Shared settings: color scheme, visibility, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Renders an `<hr>` (a separator for assistive tech).
- `border` color is faint by design. Use `accent` or `text` when the line must be perceivable.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Width and padding are on the wrapper, the line on the `<hr>`.
- Plain numbers in width are treated as %.
