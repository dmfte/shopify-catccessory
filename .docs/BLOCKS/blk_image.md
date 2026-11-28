# blk_image

## Purpose
Renders a responsive image (with an optional independent mobile image, optional link wrap, and per-breakpoint sizing/padding/visibility controls). Use it for banners, photo content, or any standalone image placed inside a layout container.

## Settings (schema)

### (top-level, no header)
- `image` — `image_picker`. Desktop image. Leave empty to hide the image on desktop.
- `image_mobile` — `image_picker`. Mobile image, shown on small screens. Independent of the desktop image — does not fall back to it.
- `alt` — `text`. Alt text override. Empty = use the image's own alt text (or none, if decorative).

### Link (header)
- `link` — `url`. Optional URL; when set, the whole image is wrapped in an `<a>`.
- `open_in_new_tab` — `checkbox`. Adds `target="_blank" rel="noopener"` to the link. Default `false`. Visible only when `link` is set.

### Image settings (header)
- `object_fit` — `select` (`cover` / `contain`). Default `cover`. `contain` may leave empty space when a minimum height is set.
- `object_position` — `select`, 9 options (`left top` … `right bottom`). Default `center`. Controls which part of the image stays visible when cropped.
- `prioritize` — `checkbox`. Default `false`. When on, sets `loading="eager"` and `fetchpriority="high"` (for above-the-fold images); when off, `loading="lazy"` and `fetchpriority="auto"`.

### Visibility (header)
- `show_desktop` — `checkbox`. Default `true`. Toggles `display: block`/`none` on desktop.
- `show_mobile` — `checkbox`. Default `true`. Toggles `display: block`/`none` on mobile (≤749px).

### Desktop settings (header)
- `width` — `select` (`fill` / `fit` / `custom`). Default `fill`. How the image shares space in a row/column.
- `custom_width` — `text`, default `"100%"`. Any CSS size; plain numbers are treated as `%`. Visible only when `width` is `custom`.
- `max_width` — `text`. Any CSS size; plain numbers treated as `%`. Empty = no limit.
- `min_width` — `text`. Any CSS size; plain numbers treated as `%`. Empty = no minimum.
- `min_height` — `range`, **min 0 / max 800 / step 20**, unit px. Default `0`. `0` = automatic (natural height); when set, image is cropped/fitted to this height via `object_fit`.
- `corner_radius` — `range`, **min 0 / max 50 / step 2**, unit px. Default `0`.

### Paddings (header, desktop) — **plain `number`, no step constraint**
- `padding_top` — `number`. Default `0`.
- `padding_bottom` — `number`. Default `0`.
- `padding_left` — `number`. Default `0`.
- `padding_right` — `number`. Default `0`.

### Mobile settings (header)
- `width_mobile` — `select` (`default` / `fill` / `fit` / `custom`). Default `default` = same as desktop `width`.
- `custom_width_mobile` — `text`. Empty = use the desktop custom width. Visible only when `width_mobile` is `custom`.
- `max_width_mobile` — `text`. Empty = use the same max-width as desktop.
- `min_width_mobile` — `text`. Empty = use the same min-width as desktop.

### Paddings (header, mobile) — **plain `number`, no step constraint**
- `padding_top_mobile` — `number`. Default `0`.
- `padding_bottom_mobile` — `number`. Default `0`.
- `padding_left_mobile` — `number`. Default `0`.
- `padding_right_mobile` — `number`. Default `0`.

**Gotcha confirmed for this block:** `min_height` and `corner_radius` are step-constrained `range` settings (step 20 and step 2 respectively), but **all eight padding settings** (`padding_top/bottom/left/right` and their `_mobile` variants) are plain `number` types with no step constraint at all — unlike `blk_richtext`, where the equivalent padding settings ARE step-constrained ranges (step 2). Don't copy a `blk_richtext` padding value assumption onto `blk_image`, or vice versa.

## Parent context / nesting
`blk_image` does not itself accept nested child blocks (no `"blocks"` key in its schema — it's a leaf block). Both `blk_flex-row.liquid` and `blk_flex-col.liquid` explicitly list `blk_image` in their accepted-children `"blocks"` schema array, so it can be placed as a child of either flex container.

## Usage notes / gotchas
- Image content comes from `image_picker` settings (`image`, `image_mobile`), not `image` type directly used inline — rendered through `image_url` + `image_tag` filters with a fixed responsive `widths` list (`240, 352, 832, 1200, 1600, 1920, 2560, 3840`) and `sizes: auto, (min-width: 750px) 100vw, 100vw`.
- `image_mobile` is fully independent of `image` — it does NOT fall back to the desktop image if left empty; add the same image to both fields if you want mobile to match desktop.
- Mobile art-direction is done via a `<picture>` element with a `<source media="(max-width: 749px)">` pointing at a `mobile_srcset` built from `image_mobile`, falling back to the main `<img>` (built from `image`) outside that breakpoint.
- `prioritize` toggles `loading`/`fetchpriority` between `eager`/`high` (above-the-fold) and `lazy`/`auto` (default) — there's no explicit aspect-ratio setting; sizing is controlled via `min_height` + `object_fit`/`object_position`.
- `width_mobile: default` cascades to the desktop `width` value, and `custom_width_mobile`/`max_width_mobile`/`min_width_mobile` each independently cascade to their desktop counterparts when left blank — these are separate fallback checks in the Liquid, not a single "mobile mirrors desktop" toggle.
- In the Shopify theme editor (`request.design_mode`) with no image set on either desktop or mobile, a placeholder state kicks in: `min-height: 150px` and a dashed outline, so the empty block is still visible while editing.
- When `link` is set, the entire `<picture>` is wrapped in an `<a>`; `block.shopify_attributes` is placed on the `<a>` in that case, or on the `<picture>` itself when there's no link.
- Style the `#shopify-block-{{ block.id }}` selector directly — there is no inner wrapper div.

## Example
```json
{
  "type": "blk_image",
  "settings": {
    "image": "shopify://shop_images/cat-banner.jpg",
    "alt": "Cat lounging on a scratching post",
    "object_fit": "cover",
    "object_position": "center",
    "prioritize": true,
    "width": "fill",
    "min_height": 400,
    "corner_radius": 8,
    "padding_top": 0,
    "padding_bottom": 0
  }
}
```
