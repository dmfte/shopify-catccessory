# blk_metaobject-list

## Purpose

Repeater over the entries of any metaobject type.

## Settings

| id | type | default | label |
|---|---|---|---|
| `metaobject_type` | text |  | Metaobject type |
| `eyebrow` | text |  | Small heading |
| `heading` | text |  | Heading |
| `limit` | range 1–50 step 1 | `12` | Maximum entries |
| `layout` | select: `cards`, `rows`, `quotes`, `accordion`, `images` | `cards` | Layout |
| `title_field` | text | `title` | Title field |
| `eyebrow_field` | text |  | Small heading field |
| `text_field` | text |  | Text field |
| `image_field` | text |  | Image field |
| `meta_fields` | text |  | Detail fields |
| `rating_field` | text |  | Rating field |
| `sort_field` | text |  | Sort field |
| `link_field` | text |  | Link field |
| `fallback_link` | url |  | Fallback link |
| `link_label` | text |  | Link label |
| `heading_level` | select: `h2`, `h3`, `h4`, `h5`, `h6`, `p` | `h3` | Title level |
| `title_size` | range 14–40 step 1 px | `24` | Title size |
| `image_ratio` | select: `1 / 1`, `4 / 3`, `3 / 4`, `16 / 9` | `4 / 3` | Image shape |
| `image_radius` | range 0–40 step 2 px | `0` | Image corner radius |
| `columns` | range 1–6 step 1 | `3` | Columns |
| `gap` | range 0–80 step 2 px | `32` | Gap between items |
| `columns_mobile` | range 1–3 step 1 | `1` | Columns (mobile) |
| `gap_mobile` | range 0–80 step 2 px | `24` | Gap between items (mobile) |

Shared settings: color scheme, visibility, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- A real list. Titles take a heading level and are the only link, stretched over the entry.
- Quotes are `figure` and `blockquote`; ratings are written as text.
- The "Link label" is decorative, because the title already names the link.

## Nesting

Child blocks are the fallback: they render only when there are no entries.

## Notes

- Fields are mapped by key, so one block serves testimonials, roles, milestones, photos and FAQ. See [DATA-MODEL](../DATA-MODEL.md).
- Shopify returns up to 50 entries. Entries sort by `sort_field`, lower first.
- Links go to `link_field`, else the entry's own page, else `fallback_link`.
- The heading lives in the block, so it disappears with an empty list.
