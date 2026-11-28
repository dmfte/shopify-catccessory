# blk_button-cat-1

## Purpose
Renders a call-to-action button clipped into a cat-shaped silhouette (a small sitting cat, ears at the left) at a fixed 40px height, with a tail-wag animation on hover. Use this variant for the compact/standard cat pose; use `blk_button-cat-2` when the taller (60px) cat artwork/pose is wanted instead — the two are otherwise interchangeable (identical settings schema).

## Settings (schema)
**Content**
- `label` — `text`. Button label text (default `"Shop Now"`).
- `link` — `url`. Destination URL for the button (falls back to `#` if empty).
- `open_in_new_tab` — `checkbox`. Adds `target="_blank" rel="noopener"` when true (default `false`).

**Size and position**
- `width` — `text` (plain, no step constraint). Free-form CSS width value (default `"100%"`); accepts any CSS unit (px, %, rem, etc.).
- `alignment` — `select` (`left` / `center` / `right`, default `center`). Not read anywhere inside this block's own file — not wired to any CSS here, so it likely only matters if a parent container (e.g. blk_flex-row/blk_flex-col) reads it for `align-self`. Not verified against those files.

**Style**
- `style` — `select` (`primary` / `secondary`, default `primary`). Toggles the `cat-btn--secondary` class to swap in the theme's secondary button colors.
- `font_size` — `range`. **min 8, max 16, step 1**, unit px, default 12. Note: not actually consumed anywhere in this file's CSS — `.cat-shape` hard-codes `font-size: 16px` in the shared `{% stylesheet %}` block, so this setting currently has no visible effect.
- `animate_tail` — `checkbox`. Adds a `cat-btn--animated` class when true (default `true`). Note: no CSS rule in this file targets `.cat-btn--animated` — the tail-waggle keyframe animation is applied unconditionally on `.cat-btn:hover .cat-shape`, so toggling this off currently has no visible effect either.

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
This block does not declare its own `"blocks"` key — it accepts no nested children. Confirmed via `blk_flex-row.liquid` and `blk_flex-col.liquid`: both explicitly list `blk_button-cat-1` (and `blk_button-cat-2`) in their accepted-children `"blocks"` schema array, so this block is droppable into either flex container.

## Usage notes / gotchas
Corrected version of the established "no scaling" note for this block: this cat button's height is fixed at 40px (set on `.cat-btn` in the shared `{% stylesheet %}` block) and there is no schema setting that changes it, so it does not scale vertically. Width, however, is **not** driven by an image/asset URL "path segment" — there is no image asset here at all. The `width` setting does double duty in plain CSS: it's applied directly as the literal `width: {{ block.settings.width }};` property on `#shopify-block-{{ block.id }}`, and it's also plugged into a `calc()` inside the `--cat-path-filled-rest` / `--cat-path-filled-waggle` CSS custom properties, specifically as `hline by calc({{ block.settings.width }} - 30px)` — a horizontal-line command inside the CSS `clip-path: shape(...)` path syntax that stretches the flat "body" segment of the hand-drawn cat outline so the artwork's belly matches the button's width. So "hbody path segment" is best understood as this horizontal-body `hline` command in the clip-path path data, not a URL segment — and CSS transforms are indeed never used for sizing.

Style the `#shopify-block-{{ block.id }}` selector directly — there is no inner wrapper div; `block.shopify_attributes` is applied straight to the `<a>` element that Shopify gives the `shopify-block-{{ block.id }}` id.

Other non-obvious behavior:
- The tail-waggle hover animation (`cat-tail-waggle` keyframes, swapping `--cat-path-filled-rest` for `--cat-path-filled-waggle`) fires on every hover regardless of the `animate_tail` setting, per the CSS gap noted above.
- `link` uses `| default: '#'`, so an empty link setting still renders a clickable (no-op) anchor rather than omitting the `href`.
- Color values come from `render 'blk-scheme-vars', scheme: cat_scheme`, where `cat_scheme` is looked up from `settings.color_schemes` by hardcoded id `'scheme-1'` — it does not expose its own color-scheme picker setting.

## Example
```json
{
  "type": "blk_button-cat-1",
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
