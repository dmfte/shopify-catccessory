# blk_metafield

## Purpose

One metafield of the closest resource, or one field of the closest metaobject.

## Settings

| id | type | default | label |
|---|---|---|---|
| `resource` | select: `product`, `collection`, `article`, `blog`, `page`, `shop`, `metaobject` | `product` | Resource |
| `metafield` | text |  | Metafield |
| `prefix` | text |  | Text before |
| `suffix` | text |  | Text after |
| `fallback` | select: `none`, `reading_time` | `none` | When empty |
| `image_alt` | text |  | Alt text |
| `heading_level` | select: `div`, `h1`, `h2`, `h3`, `h4`, `h5`, `h6` | `div` | Heading level |
| `type_preset` | select: `default`, `paragraph`, `h1`, `h2`, `h3`, `h4`, `h5`, `h6` | `default` | Text style |
| `text_size` | range 0–64 step 1 px | `0` | Text size |
| `text_color` | select: `accent`, `text`, `heading` | `text` | Text color |
| `image_radius` | range 0–40 step 2 px | `0` | Image corner radius |
| `image_max_height` | range 0–800 step 20 px | `0` | Maximum image height |
| `max_width` | range 0–1600 step 20 px | `0` | Max width |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Set a heading level when the value is a title.
- Images use the file's alt text, else `image_alt`.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Rendered by type with `snippets/blk_metafield-value.liquid`.
- Blank values render nothing, padding included.
- `reading_time` computes minutes at 200 words per minute when the article metafield is empty.
