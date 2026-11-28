# blk_collection-card

## Purpose

Collection card: image and title.

## Settings

| id | type | default | label |
|---|---|---|---|
| `collection` | collection |  | Collection |
| `title_override` | text |  | Title |
| `image` | image_picker |  | Image |
| `heading_level` | select: `h2`, `h3`, `h4`, `h5`, `h6`, `p` | `h3` | Title level |
| `type_preset` | select: `default`, `paragraph`, `h1`, `h2`, `h3`, `h4`, `h5`, `h6` | `default` | Title style |
| `image_ratio` | select: `1 / 1`, `4 / 3`, `3 / 4`, `16 / 9` | `1 / 1` | Image shape |
| `image_radius` | range 0–40 step 2 px | `4` | Image corner radius |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Only the title is a link, stretched over the card. The image is decorative.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Uses the picked collection, else `closest.collection`.
