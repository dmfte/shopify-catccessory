# blk_button-cat-2

## Purpose
Renders the same kind of call-to-action button clipped into a cat-shaped silhouette as `blk_button-cat-1`, but with a taller, different cat pose/artwork and a fixed 60px height instead of 40px. Use this variant when the taller cat artwork or the extra vertical footprint is wanted; use `blk_button-cat-1` for the compact 40px version. The settings schema is otherwise identical between the two blocks (same ids, types, defaults — only the schema `name` differs: "Cat button 2").

## Settings (schema)
**Content**
- `label` — `text`. Button label text (default `"Shop Now"`).
- `link` — `url`. Destination URL for the button (falls back to `#` if empty).
- `open_in_new_tab` — `checkbox`. Adds `target="_blank" rel="noopener"` when true (default `false`).

**Size and position**
- `width` — `text` (plain, no step constraint). Free-form CSS width value (default `"100%"`); accepts any CSS unit (px, %, rem, etc.).
- `alignment` — `select` (`left` / `center` / `right`, default `center`). Not read anywhere inside this block's own file — likely only consumed by a parent container (e.g. blk_flex-row/blk_flex-col) for `align-self`, if at all. Not verified against those files.

**Style**
- `style` — `select` (`primary` / `secondary`, default `primary`). Toggles the `cat-btn--secondary` class to swap in the theme's secondary button colors.
- `font_size` — `range`. **min 8, max 16, step 1**, unit px, default 12. Not actually consumed in this file's CSS — `.cat-shape` hard-codes `font-size: 16px` in the shared `{% stylesheet %}` block, so this setting currently has no visible effect.
- `animate_tail` — `checkbox`. Adds a `cat-btn--animated` class when true (default `true`). No CSS rule in this file targets `.cat-btn--animated` — the tail-waggle keyframe animation is applied unconditionally on `.cat-btn:hover .cat-shape`, so toggling this off currently has no visible effect either.

**Desktop settings**
- `padding_top` — `range`, **min 0, max 100, step 2**, unit px, default 0.
- `padding_bottom` — `range`, **min 0, max 100, step 2**, unit px, default 0.
- `padding_left` — `range`, **min 0, max 100, step 2**, unit px, default 0.
- `padding_right` — `range`, **min 0, max 100, step 2**, unit px, default 0.

**Mobile settings** (applied under `max-width: 749px`)
- `padding_top_mobile` — `range`, **min 0, max 100, step 2**, unit px, default 0.
- `padding_bottom_mobile` — `range`, **min 0, max 100, step 2**, unit px, default 0.
- `padding_left_mobile` — `range`, **min 0, max 100, step 2**, unit px, default 0.
- `padding_right_mobile` — `range`, **min 0, max 100, step 2**, unit px, default 0.

There are no plain `number`-type settings in this block — every numeric setting is a stepped `range`, except `width`, which is a free-form `text` field (no numeric constraint at all).

## Parent context / nesting
This block does not declare its own `"blocks"` key — it accepts no nested children. Confirmed via `blk_flex-row.liquid` and `blk_flex-col.liquid`: both explicitly list `blk_button-cat-2` (and `blk_button-cat-1`) in their accepted-children `"blocks"` schema array, so this block is droppable into either flex container.

## Usage notes / gotchas
Corrected version of the established "no scaling" note, adapted for this variant: unlike `blk_button-cat-1`'s 40px, this block explicitly overrides its height to a fixed **60px** — the shared `{% stylesheet %}` block still sets `.cat-btn { height: 40px; }`, but this file's own `{% style %}` block adds a scoped override, `#shopify-block-{{ block.id }} .cat-btn { height: 60px; }` (with a comment noting "shared with blk_button-cat-1 (40px tall)"), plus `#shopify-block-{{ block.id }} .cat-shape { padding-top: 0; }` to remove the vertical text offset that block 1 needs. There is no schema setting for height either way, so it still does not scale — it's just pinned to a different fixed value than block 1. Width is, again, **not** driven by an image/asset URL "path segment" — there is no image asset. The `width` setting is applied directly as the literal `width: {{ block.settings.width }};` property on `#shopify-block-{{ block.id }}`, and separately baked into a `calc()` inside the `--cat-path-filled-rest` / `--cat-path-filled-waggle` custom properties as `hline to calc({{ block.settings.width }} - 26px)` (note: `hline to`, not `hline by`, and a `-26px` offset — both differ slightly from block 1's `-30px`/`hline by`) — a horizontal-line command inside the CSS `clip-path: shape(...)` path that stretches the flat "body" segment of this taller cat outline to match the button's width. So "hbody path segment" is best read as this horizontal-body `hline` command in the clip-path path data, not a URL segment — CSS transforms are never used for sizing here either.

Style the `#shopify-block-{{ block.id }}` selector directly — there is no inner wrapper div; `block.shopify_attributes` is applied straight to the `<a>` element that Shopify gives the `shopify-block-{{ block.id }}` id.

Other non-obvious behavior (shared with block 1):
- The tail-waggle hover animation (`cat-tail-waggle` keyframes, swapping `--cat-path-filled-rest` for `--cat-path-filled-waggle`) fires on every hover regardless of the `animate_tail` setting, per the CSS gap noted above.
- `link` uses `| default: '#'`, so an empty link setting still renders a clickable (no-op) anchor rather than omitting the `href`.
- Color values come from `render 'blk-scheme-vars', scheme: cat_scheme`, where `cat_scheme` is looked up from `settings.color_schemes` by hardcoded id `'scheme-1'` — it does not expose its own color-scheme picker setting.

## Example
```json
{
  "type": "blk_button-cat-2",
  "settings": {
    "label": "Shop Now",
    "link": "shopify://collections/all",
    "open_in_new_tab": false,
    "width": "220px",
    "alignment": "center",
    "style": "primary",
    "font_size": 12,
    "animate_tail": true,
    "padding_top": 0,
    "padding_bottom": 0,
    "padding_left": 0,
    "padding_right": 0
  }
}
```
