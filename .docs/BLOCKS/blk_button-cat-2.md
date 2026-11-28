# blk_button-cat-2

## Purpose

Link shaped as a cat on its back, fixed 60px tall.

## Settings

| id | type | default | label |
|---|---|---|---|
| `label` | text | `Shop Now` | Label |
| `link` | url |  | Link |
| `open_in_new_tab` | checkbox | `false` | Open link in new tab |
| `style` | select: `primary`, `secondary` | `primary` | Style |
| `label_size` | range 12–20 step 1 px | `16` | Text size |
| `animate_tail` | checkbox | `true` | Wag tail on hover |
| `width_unit` | select: `%`, `px` | `%` | Width unit |
| `width_percent` | range 10–100 step 5 % | `100` | Width |
| `width_px` | range 120–600 step 5 px | `220` | Width |

Shared settings: color scheme, visibility, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Real link. Without a URL it is announced as a disabled link and is not focusable.
- The ring is on the unclipped link, so the silhouette cannot cut it off.
- The tail wags on hover and focus only when `animate_tail` is on and motion is allowed.
- "Open in new tab" is announced.
- Secondary adds a tint because most schemes have a transparent secondary background.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Markup and shape live in `snippets/blk_cat-shape.liquid` (pose 2).
- Nothing is scaled: only the body segment stretches, via `calc(100% - Npx)` in the shape.
- Browsers without `clip-path: shape()` get a rounded pill.
- Colors follow the parent scheme. Width is a range plus a unit and shrinks on narrow screens.
