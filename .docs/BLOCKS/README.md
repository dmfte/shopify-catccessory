# Theme blocks (`blk_*`)

Index of this theme's custom `blk_`-prefixed blocks (`blocks/blk_*.liquid`). Read this file first to decide which block(s) are relevant, then open only that block's own doc in this folder — avoid reading the full `.liquid` source or every doc unless you need schema-level detail this index doesn't cover.

All `blk_` blocks share one convention: they render `block.shopify_attributes` on a single root element (no inner wrapper div), styled via `#shopify-block-{{ block.id }}` — CSS overrides, including flex-sizing overrides from a parent `blk_flex-row`/`blk_flex-col`, must target that selector. `blk_cat-input-1` is the one exception (see its doc).

- [blk_background-image](blk_background-image.md) — background image + overlay/parallax applied to the *parent* block via CSS `:has()`; renders no DOM element of its own (`"tag": null`)
- [blk_blog-card](blk_blog-card.md) — single blog-article card (image, date, author, excerpt); only usable nested inside `blk_blog-carousel` in "Individual articles" mode. **Known bug:** its render call is currently misspelled and breaks that manual mode — see "Known issues" below
- [blk_blog-carousel](blk_blog-carousel.md) — horizontally-scrolling blog carousel; auto-populates from a picked blog or manually composed from nested `blk_blog-card` children, depending on its `source` setting
- [blk_button-cat-1](blk_button-cat-1.md) — CTA button clipped into a cat silhouette via CSS `clip-path`, compact pose, fixed 40px height; width set via a `width` setting that also stretches the clip-path body segment
- [blk_button-cat-2](blk_button-cat-2.md) — same button family/settings as `blk_button-cat-1`, but a taller cat pose/artwork at a fixed 60px height
- [blk_cat-input-1](blk_cat-input-1.md) — fixed, non-configurable cat-shaped text input (no settings at all); only droppable in `blk_flex-row`, **not** `blk_flex-col`
- [blk_divider](blk_divider.md) — horizontal `<hr>`-style divider line with configurable thickness/style/color and padding
- [blk_flex-col](blk_flex-col.md) — generic **vertical** flex-container layout primitive; stacks child blocks with alignment/gap/width/padding controls (desktop + mobile)
- [blk_flex-row](blk_flex-row.md) — generic **horizontal** flex-container layout primitive; arranges child blocks side by side, with optional stack-to-column on mobile
- [blk_image](blk_image.md) — responsive image block with independent desktop/mobile images, link wrap, object-fit/position, lazy/eager loading
- [blk_product-card](blk_product-card.md) — self-contained product card (image/title/description/price, optional cat-shaped SHOP NOW button, optional add-to-cart form); no swatches/variant picker/gallery, no delegation to other product snippets
- [blk_richtext](blk_richtext.md) — rich text block (paragraphs + h1–h6) with per-tag font-size overrides, brand color, and responsive padding/alignment

## Container acceptance at a glance

`blk_flex-row` and `blk_flex-col` are the two layout containers almost everything else nests inside. Both accept: `blk_richtext`, `blk_background-image`, `blk_button-cat-1`, `blk_button-cat-2`, `blk_image`, `blk_divider`, `blk_product-card`, `blk_blog-carousel`, and each other. Two exceptions:
- `blk_cat-input-1` — accepted by `blk_flex-row` only.
- `blk_blog-card` — accepted by neither; it only nests inside `blk_blog-carousel`.

## Known issues

- **`blk_blog-card` render typo**: `blocks/blk_blog-card.liquid` renders `{% render 'blk-blog-card', ... %}` (hyphen), but the shared snippet is `snippets/blk_blog-card.liquid` (underscore) — no hyphenated snippet exists. This breaks every manually-placed `blk_blog-card` instance (i.e. `blk_blog-carousel`'s `source: "manual"` mode) with a Liquid asset-not-found error. The carousel's default auto-populate mode (`source: "blog"`) is unaffected, since `blk_blog-carousel.liquid` renders the correctly-named snippet directly and bypasses this block file. Fix: change the render target to `'blk_blog-card'` (underscore).

## Settings-schema gotcha

Identically-named/purposed settings (especially paddings) are NOT consistently typed across blocks — some are step-constrained `range` (Shopify rejects any value that isn't `min + k*step`), others are plain `number` (any integer). Always check the specific block's own doc/schema rather than assuming based on another block:
- Plain `number` paddings (no step): `blk_flex-row`, `blk_flex-col`, `blk_image`.
- Step-2 `range` paddings: `blk_button-cat-1`, `blk_button-cat-2`, `blk_divider`, `blk_richtext`, `blk_blog-carousel`.
