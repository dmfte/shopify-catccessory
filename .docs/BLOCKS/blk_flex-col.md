# blk_flex-col

## Purpose
Generic vertical flex-container layout primitive — the column counterpart to `blk_flex-row`. Renders a `display: flex; flex-direction: column` wrapper with no visual content of its own, used to stack other blocks vertically and control their sizing, spacing, alignment, and padding. Together with `blk_flex-row` this is the theme's core layout building block.

## Settings (schema)
Same shape as `blk_flex-row` but there is no `stack_mobile`/`reverse_mobile` pair (a column has nothing to "stack" — it's always column layout) and the alignment axes are already column-oriented:
- **Appearance**: `inherit_color_scheme` (checkbox, default true), `color_scheme` (color_scheme, shown when not inheriting)
- **Visibility**: `show_desktop`, `show_mobile` (checkboxes, default true)
- **Anchor link**: `anchor_id` (text, handleized) + `anchor_offset` (number, px) — same invisible-anchor-span mechanism as `blk_flex-row`
- **Desktop settings**: `gap` (range 0–100px, step 2), `horizontal_alignment` (left/center/right/stretch → `align-items`, cross-axis), `vertical_alignment` (top/middle/bottom/space_between → `justify-content`, main-axis), `width` (fill/fit/custom), `custom_width` (text), `max_width`/`min_width` (text), `min_height` (range 0–800px, step 20), `corner_radius` (range 0–50px, step 2)
- **Paddings**: `padding_top/bottom/left/right` — plain `number`, no step constraint
- **Mobile settings**: `gap_mobile`, `horizontal_alignment_mobile`, `vertical_alignment_mobile` (same options as desktop, no axis swap since it's a column at both breakpoints), `width_mobile` (default = "Same as desktop"), `custom_width_mobile`, `max_width_mobile`, `min_width_mobile`, mobile paddings (plain `number`, no step)

Note the alignment axis meaning is the *opposite* of `blk_flex-row`'s desktop axes: here `horizontal_alignment` maps to `align-items` (cross-axis) and `vertical_alignment` maps to `justify-content` (main-axis), because the flex direction is column.

## Parent context / nesting
- No parent restriction of its own — droppable anywhere a container's `blocks` schema allows `blk_flex-col` (typically inside `blk_flex-row`, another `blk_flex-col`, or a section's block list).
- **Accepts as children** (its `blocks` schema whitelist): `@theme`, `@app`, `blk_flex-col` (self-nesting), `blk_flex-row`, `blk_richtext`, `blk_background-image`, `blk_button-cat-1`, `blk_button-cat-2`, `blk_image`, `blk_divider`, `blk_product-card`, `blk_blog-carousel`.
- **Does not** accept `blk_cat-input-1` (unlike `blk_flex-row`, which does) or `blk_blog-card` (carousel-slide-only child of `blk_blog-carousel`).

## Usage notes / gotchas
- Style `#shopify-block-{{ block.id }}` directly — no inner wrapper div.
- `width: fill` → `flex-grow: 1; flex-basis: 0`; `width: custom` → literal `width` from `custom_width`.
- `max_width`/`min_width`/`custom_width` are free-form `text`; a bare number is auto-suffixed with `%`.
- Paddings (desktop and mobile, all four sides) are plain `number` type here — no `range`/`step` to satisfy.
- If a child needs to be full-width on mobile but constrained on desktop (a common pattern in this theme), set `width: custom` + `max_width: "50%"` on desktop and `width_mobile: custom` + `custom_width_mobile: "100%"` on the child.

## Example
```json
{
  "type": "blk_flex-col",
  "settings": {
    "gap": 24,
    "horizontal_alignment": "left",
    "width": "custom",
    "custom_width": "600px",
    "padding_left": 48
  },
  "blocks": {
    "title": { "type": "blk_richtext", "settings": { "richtext": "<h2>Heading</h2>" } },
    "body": { "type": "blk_richtext", "settings": { "richtext": "<p>Copy goes here.</p>" } }
  },
  "block_order": ["title", "body"]
}
```
