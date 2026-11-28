# blk_blog-carousel

## Purpose
Renders a horizontally-scrolling slideshow of blog article cards, either auto-populated from a merchant-selected blog or manually composed from individually-picked "Blog card" child blocks. Use it wherever a blog-post carousel/slider section is needed; it owns the slideshow chrome (nav arrows, responsive column counts, color scheme, padding) and delegates the actual card markup and slide mechanics to other files (see below).

## Settings (schema)
- `source` (select: `blog` "Blog (auto-populate)" / `manual` "Individual articles", default `blog`) — chooses whether slides come from a real blog object or from nested `blk_blog-card` child blocks.
- `blog` (`blog` picker) — the specific blog to pull articles from; only used when `source` is `blog`. Note: this is a merchant-selected blog resource, **not** automatically "whatever blog is in the current page context" — on a blog/article template it will not auto-show the blog being viewed unless that same blog is explicitly picked here.
- `article_limit` (`range`, **min 2, max 20, step 1**, default `8`, `visible_if source == 'blog'`) — how many articles to pull via `{% paginate blog.articles by article_limit %}`.
- **Card** (all `visible_if source == 'blog'` — these only affect the auto-populate path):
  - `show_image` (checkbox, default `true`).
  - `image_height` (select `small`/`medium`/`large`, default `medium`).
  - `card_corner_radius` (`range`, **min 0, max 40, step 2**, unit `px`, default `0`) — note the id here is `card_corner_radius`, not `corner_radius` (that's `blk_blog-card`'s own id for the same concept).
  - `show_date` (checkbox, default `true`).
  - `show_author` (checkbox, default `true`).
  - `show_excerpt` (checkbox, default `true`).
  - `excerpt_words` (`range`, **min 5, max 60, step 5**, default `20`).
- **Appearance**
  - `inherit_color_scheme` (checkbox, default `true`).
  - `color_scheme` (`color_scheme`, default `scheme-1`, shown when not inheriting).
- **Desktop settings**
  - `columns` (`range`, **min 1, max 6, step 1**, default `3`).
  - `columns_gap` (`range`, **min 0, max 60, step 2**, unit `px`, default `12`).
  - `icons_style` (select: `arrow` / `chevron` / `arrows_large` / `chevron_large` / `none`, default `arrow`) — nav-arrow icon; `none` hides arrows entirely (`show_arrows` becomes false).
  - `icons_shape` (select: `none` / `circle` / `square`, default `none`, `visible_if icons_style != 'none'`) — background shape behind the nav icons.
  - `padding_top` / `padding_bottom` / `padding_left` / `padding_right` — each a `range`, **min 0, max 100, step 2**, unit `px`, default `0`. (Unlike `blk_flex-row`, these paddings ARE step-constrained ranges, not plain `number`.)
- **Mobile settings**
  - `mobile_columns` (select, options `"1"`/`"2"` as **strings**, default `"1"`) — a select, not a range/number, so only exactly 1 or 2 columns are selectable on mobile.
  - `padding_top_mobile` / `padding_bottom_mobile` / `padding_left_mobile` / `padding_right_mobile` — each a `range`, **min 0, max 100, step 2**, unit `px`, default `0`.
- `"blocks"`: `[{ "type": "blk_blog-card" }]` — see Parent context.
- Presets: "Blog carousel" under category "Custom blocks".

## Parent context / nesting
Has no parent restriction of its own — droppable wherever a containing block/section's own `"blocks"` schema allows `blk_blog-carousel` (confirmed: both `blk_flex-row.liquid` and `blk_flex-col.liquid` explicitly list `blk_blog-carousel` in their accepted-children arrays).

**It does accept nested blocks**: `"blocks": [{ "type": "blk_blog-card" }]`. This is the *only* entry — no `@theme`/`@app` wildcard is present here (unlike `blk_flex-row`/`blk_flex-col`, which mix wildcards with an explicit type list). So structurally this block is deliberately restrictive: the schema will only ever let a merchant add `blk_blog-card` blocks underneath it, confirming `blk_blog-card` really is meant as this carousel's dedicated child/slide type — matching the assumption that `blk_blog-card` isn't a general-purpose flex-row/flex-col child. However, note the important nuance: those nested `blk_blog-card` blocks are only actually *rendered* when `source` is `"manual"` (via `{% content_for 'blocks' %}`, inside the `is_manual` branch). When `source` is `"blog"` (the default), any nested `blk_blog-card` blocks the merchant has added are simply not rendered at all — the carousel instead loops `blog.articles` itself and renders the shared card snippet directly (see Usage notes). A merchant could add "Blog card" blocks in the editor's block list and see no effect until they switch Source to "Individual articles."

## Usage notes / gotchas
- Style the `#shopify-block-{{ block.id }}` selector directly — there is no inner wrapper div.
- Two distinct, mutually-exclusive rendering paths depending on `source`:
  1. **`manual`** ("Individual articles"): delegates to whatever nested `blk_blog-card` block instances the merchant added, via `{% content_for 'blocks' %}`. Each one renders itself independently (own settings, own slide-sizing CSS) — see `.docs/BLOCKS/blk_blog-card.md` for a likely render-name bug (`'blk-blog-card'` vs the real `'blk_blog-card'` snippet) that affects exactly this path.
  2. **`blog`** (auto-populate, default): loops `{% for article in articles %}` (articles pulled from `blog.articles` via `{% paginate ... by article_limit %}`) and, for each article, renders the shared snippet directly — `{% render 'blk_blog-card', article: article, show_image: ..., ... %}` (correct underscore name; this one resolves fine since `snippets/blk_blog-card.liquid` exists) — wrapped in a plain `<div class="bcarousel-slide">` for sizing. It does **not** go through the `blocks/blk_blog-card.liquid` block file in this path at all.
  - `snippets/blk_blog-card.liquid`'s own doc comment states it's "shared by blk_blog-card (manual slides) and blk_blog-carousel (auto-populated slides) so both sources render identical card markup" — confirming this shared snippet, not either block file, is the intended single source of truth for card markup.
- Delegates the actual slideshow mechanics (track, arrows, slide wrapper elements) to `{% render 'slideshow', ... %}` (`snippets/slideshow.liquid`), passing `class: 'bcarousel'`, `infinite: false`, `initial_slide: 0`, `auto_hide_controls: false`. There is **no autoplay setting** exposed anywhere in this block's schema — autoplay is not configurable, and looping/infinite is hardcoded off.
- Color scheme override renders via `{% render 'blk-scheme-vars', scheme: scheme %}` (`snippets/blk-scheme-vars.liquid` — this one's hyphenated name is correct and the file exists, unlike the `blk-blog-card` snippet reference noted on the card block's doc) — only when `inherit_color_scheme` is false; otherwise it inherits ambient scheme from context and sets no background-color override.
- Empty/hint states: in `request.design_mode` (theme editor) with `source: blog`, shows a dashed-outline `.bcarousel-empty-hint` placeholder if no blog is selected ("Select a blog") or the selected blog has 0 articles ("This blog has no articles yet"). Outside design mode, if there are 0 slides (`slide_count == 0`), the block renders **nothing at all** — so "the carousel isn't showing on the live storefront" can simply mean an unselected/empty blog, not necessarily a bug.
- Responsive columns: desktop `columns` is a free `range` (1–6); mobile `mobile_columns` is a **select** restricted to only `"1"` or `"2"` — different control types for the same concept, don't expect a mobile range.
- Image "aspect ratio" is really just the `image_height` small/medium/large bucket select (actual CSS behind `.bcard-image--small/medium/large` lives outside this file), not a literal numeric aspect-ratio setting.
- Blog source is always the explicitly-selected `blog` setting — never inferred from the current page/blog/article context.

## Example
```json
{
  "type": "blk_blog-carousel",
  "settings": {
    "source": "manual",
    "columns": 3,
    "columns_gap": 12,
    "icons_style": "arrow",
    "icons_shape": "circle",
    "mobile_columns": "1",
    "inherit_color_scheme": true
  },
  "blocks": {
    "card_1": {
      "type": "blk_blog-card",
      "settings": {
        "article": "my-blog/my-first-post",
        "show_image": true,
        "image_height": "medium",
        "show_date": true,
        "show_author": true,
        "show_excerpt": true,
        "excerpt_words": 20
      }
    },
    "card_2": {
      "type": "blk_blog-card",
      "settings": { "article": "my-blog/my-second-post" }
    }
  },
  "block_order": ["card_1", "card_2"]
}
```
