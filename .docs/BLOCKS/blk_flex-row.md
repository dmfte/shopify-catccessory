# blk_flex-row

## Purpose
Generic horizontal flex-container layout primitive. Renders a `display: flex; flex-direction: row` wrapper with no visual content of its own — it exists to arrange other blocks side by side and control their sizing, spacing, alignment, padding, and responsive stacking. This is one of the two foundational layout blocks (with `blk_flex-col`) used to build almost every custom section layout in this theme.

## Settings (schema)
- **Appearance**: `inherit_color_scheme` (checkbox, default true), `color_scheme` (color_scheme, shown when not inheriting)
- **Visibility**: `show_desktop`, `show_mobile` (checkboxes, default true) — toggles `display: none` per breakpoint (mobile breakpoint: `max-width: 749px`)
- **Anchor link**: `anchor_id` (text, handleized) + `anchor_offset` (number, px) — renders an invisible `<span id="...">` inside the row so buttons elsewhere can link to `#anchor_id`, with scroll offset for sticky headers
- **Desktop settings**: `gap` (range 0–100px, step 2), `horizontal_alignment` (left/center/right/space_between → `justify-content`), `vertical_alignment` (top/middle/bottom/stretch → `align-items`), `wrap` (checkbox, allows items to wrap), `width` (fill/fit/custom), `custom_width` (text, any CSS size; plain numbers treated as %, only when `width: custom`), `max_width` / `min_width` (text, any CSS size, no unit inference beyond plain-number-as-%), `min_height` (range 0–800px, step 20, 0 = auto), `corner_radius` (range 0–50px, step 2)
- **Paddings**: `padding_top/bottom/left/right` — plain `number` type, **no step constraint**
- **Mobile settings**: `stack_mobile` (checkbox, default true — switches to `flex-direction: column`), `reverse_mobile` (checkbox, only visible when stacked — `column-reverse`), `gap_mobile`, `horizontal_alignment_mobile`, `vertical_alignment_mobile`, `width_mobile` (default = "Same as desktop"), `custom_width_mobile`, `max_width_mobile`, `min_width_mobile`, and mirrored mobile paddings (also plain `number`, no step)

Note: when `stack_mobile` is true, the mobile horizontal/vertical alignment axes swap meaning (horizontal becomes cross-axis `align-items`, vertical becomes main-axis `justify-content`) to match the column layout — see the `{% liquid %}` block's mobile `case` branches if you need to reason about actual rendered alignment.

## Parent context / nesting
- Has no parent restriction of its own (drop wherever the container's own `blocks` schema allows a `blk_flex-row`, e.g. inside another `blk_flex-row`, `blk_flex-col`, or a section's block list).
- **Accepts as children** (its `blocks` schema whitelist): `@theme`, `@app`, `blk_flex-row` (self-nesting), `blk_flex-col`, `blk_richtext`, `blk_background-image`, `blk_button-cat-1`, `blk_button-cat-2`, `blk_image`, `blk_divider`, `blk_product-card`, `blk_blog-carousel`, `blk_cat-input-1`.
- Notably does **not** list `blk_blog-card` — that block is a carousel-slide-only child of `blk_blog-carousel`, not droppable directly into a row/column.
- Differs from `blk_flex-col`'s accepted-children list by including `blk_cat-input-1` (flex-col does not accept it).

## Usage notes / gotchas
- Style the `#shopify-block-{{ block.id }}` selector directly — no inner wrapper div exists, so any override must target that ID (see the "Theme block wrapper id" convention used across all `blk_` blocks).
- `width: fill` sets `flex-grow: 1; flex-basis: 0` — use this to make a child row/column stretch to share remaining space with siblings; `custom` sets a literal `width`.
- `max_width`/`min_width`/`custom_width` are free-form `text` settings (no range/step to worry about) — a bare number like `50` is auto-suffixed with `%`, anything else (`300px`, `40vw`, `calc(...)`) passes through as-is.
- All four padding settings (desktop and mobile) are plain `number` type here, not `range` — unlike some other blocks in this theme, there is **no `step` constraint** to satisfy when setting these in template JSON.
- The anchor span is only rendered when `anchor_id` is non-blank; don't rely on it existing otherwise.

## Example
```json
{
  "type": "blk_flex-row",
  "settings": {
    "gap": 24,
    "horizontal_alignment": "center",
    "vertical_alignment": "middle",
    "width": "custom",
    "custom_width": "1400px",
    "padding_top": 100,
    "padding_bottom": 100,
    "stack_mobile": true,
    "gap_mobile": 24
  },
  "blocks": {
    "col_1": { "type": "blk_flex-col", "settings": {} },
    "col_2": { "type": "blk_flex-col", "settings": {} }
  },
  "block_order": ["col_1", "col_2"]
}
```
