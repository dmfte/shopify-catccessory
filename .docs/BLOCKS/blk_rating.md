# blk_rating

## Purpose

Star rating from the standard review metafields.

## Settings

| id | type | default | label |
|---|---|---|---|
| `product` | product |  | Product |
| `link` | url |  | Link |
| `show_value` | checkbox | `true` | Show value |
| `show_count` | checkbox | `true` | Show number of reviews |
| `star_size` | range 12–32 step 2 px | `18` | Star size |
| `text_size` | range 12–24 step 1 px | `15` | Text size |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- The rating is text; the stars are decorative.
- Never color alone: filled, half and empty stars differ in shape.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Reads `reviews.rating` and `reviews.rating_count`, filled by review apps.
- Renders nothing without reviews.
