# blk_accordion

## Purpose

Group of disclosure rows.

## Settings

| id | type | default | label |
|---|---|---|---|
| `icon` | select: `plus`, `chevron` | `plus` | Icon |
| `show_dividers` | checkbox | `true` | Show dividers |
| `exclusive` | checkbox | `false` | One row open at a time |
| `row_padding` | range 0–40 step 2 px | `16` | Row padding |
| `title_size` | range 14–32 step 1 px | `18` | Title size |
| `title_size_mobile` | range 14–32 step 1 px | `17` | Title size (mobile) |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Native `<details>`: works without JavaScript and with find-in-page.
- `exclusive` closes the other rows through script; nothing is lost without it.

## Nesting

Accepts `blk_accordion-item` only.

## Notes

- Row look comes from this block's custom properties.
