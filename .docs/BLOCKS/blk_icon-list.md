# blk_icon-list

## Purpose

List with icons or numbers: trust bullets, contact details, steps.

## Settings

| id | type | default | label |
|---|---|---|---|
| `marker` | select: `icon`, `icon-tint`, `icon-filled`, `icon-outline`, `number-filled`, `number-outline`, `number-plain` | `icon` | Marker |
| `item_layout` | select: `beside`, `above` | `beside` | Marker position |
| `icon_size` | range 12–40 step 2 px | `20` | Icon size |
| `marker_size` | range 24–72 step 2 px | `44` | Circle size |
| `marker_gap` | range 0–40 step 2 px | `10` | Gap between marker and text |
| `text_size` | range 12–24 step 1 px | `16` | Text size |
| `title_size` | range 14–32 step 1 px | `24` | Title size |
| `text_color` | select: `accent`, `text`, `heading` | `text` | Text color |
| `aria_label` | text |  | Accessible name |
| `columns` | range 1–4 step 1 | `1` | Columns |
| `gap` | range 0–80 step 2 px | `14` | Gap between items |
| `gap_mobile` | range 0–80 step 2 px | `14` | Gap between items (mobile) |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- A real `ul`, or `ol` when numbered. Markers are decorative.
- Name the list when no heading introduces it.

## Nesting

Accepts `blk_icon-list-item` only.

## Notes

- Numbers are CSS counters and follow the block order.
- One column on mobile, marker beside the text.
