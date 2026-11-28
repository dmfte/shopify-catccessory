# blk_divider

## Purpose
Renders a horizontal divider line with customizable thickness, style, color, and padding. Use it to visually separate sections of content with optional spacing.

## Settings (schema)
- **color** (color) — The line color; leave empty to use the theme's default border color
- **thickness** (range: min 1, max 10, step 1, default 1) — The line thickness in pixels
- **style** (select) — The line style: solid, dashed, or dotted; default solid
- **width** (text, default "100%") — The divider width as a CSS value (e.g., %, px, rem)

### Desktop settings
- **padding_top** (range: min 0, max 100, step 2, default 0) — Top padding in pixels
- **padding_bottom** (range: min 0, max 100, step 2, default 0) — Bottom padding in pixels
- **padding_left** (range: min 0, max 100, step 2, default 0) — Left padding in pixels
- **padding_right** (range: min 0, max 100, step 2, default 0) — Right padding in pixels

### Mobile settings
- **padding_top_mobile** (range: min 0, max 100, step 2, default 0) — Top padding on mobile in pixels
- **padding_bottom_mobile** (range: min 0, max 100, step 2, default 0) — Bottom padding on mobile in pixels
- **padding_left_mobile** (range: min 0, max 100, step 2, default 0) — Left padding on mobile in pixels
- **padding_right_mobile** (range: min 0, max 100, step 2, default 0) — Right padding on mobile in pixels

## Parent context / nesting
This block does not accept nested child blocks. Both blk_flex-row and blk_flex-col explicitly list this block in their accepted-children schema, so it can be nested inside either of them.

## Usage notes / gotchas
The divider is implemented using the CSS `rule` property within a flex container. Style the `#shopify-block-{{ block.id }}` selector directly — there is no inner wrapper div, so CSS overrides (including flex-sizing overrides when nested in blk_flex-row/blk_flex-col) must target that ID. All padding settings enforce a step of 2, so valid values are 0, 2, 4, 6, 8, etc. (Shopify rejects values that don't match `min + k*step`).

## Example
```json
{
  "type": "blk_divider",
  "settings": {
    "color": "#cccccc",
    "thickness": 2,
    "style": "solid",
    "width": "80%",
    "padding_top": 20,
    "padding_bottom": 20,
    "padding_left": 0,
    "padding_right": 0
  }
}
```
