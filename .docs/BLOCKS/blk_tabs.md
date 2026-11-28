# blk_tabs

## Purpose

Tabs.

## Settings

| id | type | default | label |
|---|---|---|---|
| `aria_label` | text |  | Accessible name |
| `gap` | range 0–60 step 2 px | `24` | Gap between tabs and content |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- ARIA tabs pattern: roving tabindex, arrow keys, Home and End, automatic activation.
- Without JavaScript the panels are stacked sections with headings.

## Nesting

Accepts `blk_tab` only.

## Notes

- The tablist is built from the child titles.
