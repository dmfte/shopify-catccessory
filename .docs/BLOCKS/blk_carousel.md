# blk_carousel

## Purpose

Carousel of any blocks.

## Settings

| id | type | default | label |
|---|---|---|---|
| `carousel_label` | text | `Carousel` | Accessible name |
| `show_arrows` | checkbox | `true` | Show arrows |
| `columns` | range 1–6 step 1 | `3` | Columns |
| `columns_gap` | range 0–60 step 2 px | `16` | Gap between cards |
| `columns_mobile` | range 1–3 step 0.2 | `1.2` | Columns (mobile) |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Named region; the track is a focusable scroll area that works without JavaScript.
- Arrows use `aria-disabled`, so focus stays on them at the ends. Presses are announced.
- Smooth scrolling is off for reduced motion.

## Nesting

Accepts every block. Each direct child is one slide.

## Notes

- Markup and script live in `snippets/blk_carousel.liquid`, shared with the blog carousel.
- Slides are sized by the carousel, whatever width the child block asks for.
- Decimals in the mobile columns show part of the next slide.
