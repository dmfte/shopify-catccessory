# blk_blog-card

## Purpose

One article card.

## Settings

| id | type | default | label |
|---|---|---|---|
| `article` | article |  | Article |
| `heading_level` | select: `h2`, `h3`, `h4`, `h5`, `h6`, `p` | `h3` | Title level |
| `type_preset` | select: `default`, `paragraph`, `h1`, `h2`, `h3`, `h4`, `h5`, `h6` | `default` | Title style |
| `show_image` | checkbox | `true` | Show image |
| `image_height` | select: `small`, `medium`, `large` | `medium` | Image height |
| `image_corner_radius` | range 0–40 step 2 px | `0` | Image corner radius |
| `show_date` | checkbox | `true` | Show date |
| `show_author` | checkbox | `true` | Show author |
| `show_excerpt` | checkbox | `true` | Show excerpt |
| `excerpt_words` | range 5–60 step 5 | `20` | Excerpt length |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- An `<article>` whose only link is the title, stretched over the card.
- Title level is configurable (default h3). The image is decorative.

## Nesting

No children. Fits `blk_blog-carousel`, `blk_carousel` and flex rows.

## Notes

- Markup lives in `snippets/blk_blog-card.liquid`, shared with the blog carousel.
- Uses the picked article, else `closest.article`.
- Fills its row, or one slide of a carousel.
