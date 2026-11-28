# blk_icon-list-item

## Purpose

One row of `blk_icon-list`.

## Settings

| id | type | default | label |
|---|---|---|---|
| `icon` | select: `none`, `check`, `mail`, `pin`, `clock`, `phone`, `truck`, `return`, `leaf`, `heart`, `star`, `paw`, `arrow-right`, `instagram`, `youtube`, `facebook` | `check` | Icon |
| `eyebrow` | text |  | Small heading |
| `title` | text |  | Title |
| `heading_level` | select: `h2`, `h3`, `h4`, `h5`, `h6`, `p` | `p` | Title level |
| `link` | url |  | Title link |
| `richtext` | richtext | `<p>Add your text here.</p>` | Text |

## Accessibility

- Only the title is a link.
- Titles take a heading level; "Not a heading" is the default.

## Nesting

Inside `blk_icon-list` only.

## Notes

- Schema has `"tag": null`: the root is the `<li>`.
- A row without text renders nothing.
