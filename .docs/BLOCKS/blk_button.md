# blk_button

## Purpose

Plain button, text link or icon button.

## Settings

| id | type | default | label |
|---|---|---|---|
| `label` | text | `Button` | Label |
| `link` | url |  | Link |
| `open_in_new_tab` | checkbox | `false` | Open link in new tab |
| `style` | select: `primary`, `secondary`, `link`, `icon` | `primary` | Style |
| `icon` | select: `none`, `check`, `mail`, `pin`, `clock`, `phone`, `truck`, `return`, `leaf`, `heart`, `star`, `paw`, `arrow-right`, `instagram`, `youtube`, `facebook` | `none` | Icon |
| `outline` | checkbox | `false` | Outlined icon |
| `label_size` | range 12–24 step 1 px | `16` | Text size |
| `button_radius` | range 0–50 step 2 px | `4` | Button corner radius |
| `full_width` | checkbox | `false` | Full width |
| `cover_container` | checkbox | `false` | Make the whole container clickable |

Shared settings: color scheme, visibility, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Without a URL it is announced as a disabled link.
- Icon buttons keep the label as their accessible name; 44px target.
- `cover_container` stretches the link over its flex container, so cards stay one short link.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Markup lives in `snippets/blk_button.liquid`.
