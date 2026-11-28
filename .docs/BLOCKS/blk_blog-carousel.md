# blk_blog-carousel

## Purpose

Carousel of article cards, from a blog or hand-picked.

## Settings

| id | type | default | label |
|---|---|---|---|
| `source` | select: `blog`, `manual` | `blog` | Source |
| `blog` | blog |  | Blog |
| `article_limit` | range 2–20 step 1 | `8` | Articles to show |
| `carousel_label` | text |  | Accessible name |
| `heading_level` | select: `h2`, `h3`, `h4`, `h5`, `h6`, `p` | `h3` | Title level |
| `type_preset` | select: `default`, `paragraph`, `h1`, `h2`, `h3`, `h4`, `h5`, `h6` | `default` | Title style |
| `show_image` | checkbox | `true` | Show image |
| `image_height` | select: `small`, `medium`, `large` | `medium` | Image height |
| `card_corner_radius` | range 0–40 step 2 px | `0` | Image corner radius |
| `show_date` | checkbox | `true` | Show date |
| `show_author` | checkbox | `true` | Show author |
| `show_excerpt` | checkbox | `true` | Show excerpt |
| `excerpt_words` | range 5–60 step 5 | `20` | Excerpt length |
| `columns` | range 1–6 step 1 | `3` | Columns |
| `columns_gap` | range 0–60 step 2 px | `12` | Gap between cards |
| `show_arrows` | checkbox | `true` | Show arrows |
| `mobile_columns` | select: `1`, `2` | `1` | Columns |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Same keyboard, announcement and motion behavior as `blk_carousel`.
- Named by `carousel_label`, or the blog title.
- Cards follow `blk_blog-card` semantics.

## Nesting

Accepts `blk_blog-card` only.

## Notes

- Markup and script live in `snippets/blk_carousel.liquid`.
- Uses the picked blog, else `closest.blog`.
- In manual mode each child card keeps its own settings.
