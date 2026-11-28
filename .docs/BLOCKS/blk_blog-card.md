# blk_blog-card

## Purpose
Renders a single blog article as a card (image, date, author, truncated excerpt, link to the article). It exists as a nested "slide" block for `blk_blog-carousel`'s manual/"Individual articles" mode — pick an article per card — and is not meant to be dropped into a generic layout container on its own.

## Settings (schema)
- `article` (`article` picker, no header/group) — the specific article this card shows. Only meaningful when the card is manually placed (see Parent context); ignored when the card's markup is produced by the carousel's auto-populate loop, which supplies its own `article` value instead.
- **Card**
  - `show_image` (checkbox, default `true`) — whether to render the article image.
  - `image_height` (select: `small` / `medium` / `large`, default `medium`, `visible_if show_image`) — image size bucket, not a numeric aspect ratio.
  - `corner_radius` (`range`, **min 0, max 40, step 2**, unit `px`, default `0`, `visible_if show_image`) — image corner radius.
  - `show_date` (checkbox, default `true`).
  - `show_author` (checkbox, default `true`).
  - `show_excerpt` (checkbox, default `true`).
  - `excerpt_words` (`range`, **min 5, max 60, step 5**, default `20`, `visible_if show_excerpt`) — word count the excerpt is truncated to.
- No plain `number` settings on this block — every numeric setting here is a `range` with an explicit `step`.
- Presets: "Blog card" under category "Custom blocks".

## Parent context / nesting
This block has no `"blocks"` key of its own — it's a leaf block and accepts no nested children.

Confirmed relationship: `blk_blog-card` **is** listed as an accepted nested child in `blk_blog-carousel.liquid`'s own schema — `"blocks": [{ "type": "blk_blog-card" }]` is the *only* entry in that array (no `@theme`/`@app` wildcard alongside it, unlike `blk_flex-row`/`blk_flex-col`). That nested-blocks list is only actually rendered when the carousel's `source` setting is `"manual"` ("Individual articles"); it is skipped entirely when `source` is `"blog"` (the default, auto-populate mode).

I independently re-checked `blk_flex-row.liquid` and `blk_flex-col.liquid`'s own `"blocks"` arrays: both explicitly list `blk_blog-carousel` but neither explicitly lists `blk_blog-card` (both do include generic `@theme`/`@app` wildcard entries alongside their explicit type lists, but `blk_blog-card` is never named). This matches the existing note already in `.docs/BLOCKS/blk_flex-row.md` ("Notably does not list `blk_blog-card`"). So in practice `blk_blog-card`'s only real placement path in this theme is as a nested child of `blk_blog-carousel`, and only takes effect when that carousel's Source is set to "Individual articles."

## Usage notes / gotchas
- Style the `#shopify-block-{{ block.id }}` selector directly — there is no inner wrapper div.
- This block's own `{% style %}` sizes it as a carousel slide via `flex: 0 0 auto` and a `width: calc(...)` that reads `--bcarousel-gap`, `--bcarousel-mobile-columns`, and `--bcarousel-columns` custom properties. Those variables are only ever *defined* by the parent `blk_blog-carousel`'s own `{% style %}` block — so this card's width math is meaningless outside a `blk_blog-carousel` wrapper (it silently falls back to the hardcoded `var(..., 12px)` / `var(..., 1)` / `var(..., 3)` fallback defaults if used elsewhere).
- **Likely bug, relevant to debugging blank/missing manual-mode cards**: the block's body renders `{% render 'blk-blog-card', ... %}` (hyphen between `blk` and `blog`). No file named `snippets/blk-blog-card.liquid` (hyphen) exists in this repo — the only shared card-rendering snippet is `snippets/blk_blog-card.liquid` (underscore). That snippet's own doc comment says it's "shared by blk_blog-card (manual slides) and blk_blog-carousel (auto-populated slides) so both sources render identical card markup," confirming the render call is meant to hit that file. As written, this render call's name doesn't match any snippet on disk, which would produce a Liquid "could not find asset" error at render time for every manually-placed `blk_blog-card` instance (i.e. carousel `source: "manual"` mode). If a carousel isn't showing manual-mode slides, this typo is the first thing to check/fix (rename the render target to `'blk_blog-card'`, underscore).
- The carousel's default "blog" auto-populate mode does **not** go through this block file at all — `blk_blog-carousel.liquid` loops articles itself and calls `{% render 'blk_blog-card', ... %}` (correct underscore name) directly against the shared snippet, bypassing this block entirely. So the on-screen cards you see in the default auto-populate mode are unaffected by the bug above; only the manual/"Individual articles" nested-block path routes through this block's buggy render call.
- Field-name mismatch to watch for: this block's corner-radius setting is `corner_radius`, but `blk_blog-carousel`'s own mirrored "Card" settings (used in blog/auto mode) call the equivalent setting `card_corner_radius`. Don't confuse the two ids when editing template JSON.
- Link behavior (from the shared snippet): the whole card is an `<a class="bcard" href="{{ article.url }}">` — clicking anywhere on the card navigates to the article.
- Empty state: when `article` is blank, the shared snippet shows a "Select an article" placeholder only inside `request.design_mode` (theme editor); on the live storefront it renders nothing.

## Example
```json
{
  "type": "blk_blog-card",
  "settings": {
    "article": "my-blog/my-first-post",
    "show_image": true,
    "image_height": "medium",
    "corner_radius": 0,
    "show_date": true,
    "show_author": true,
    "show_excerpt": true,
    "excerpt_words": 20
  }
}
```
