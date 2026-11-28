# blk_background-image

## Purpose
Applies a background image to the parent block (via `:has()` selector), covering the whole parent while preserving aspect ratio. Use it to add a background image to any section or container with optional overlay tinting and parallax scroll effect.

## Settings (schema)
- **image** (image_picker) — The desktop background image; covers the whole parent keeping its original aspect ratio; parts may be cropped
- **image_mobile** (image_picker) — Optional mobile-specific background image; leave empty to use the same image as desktop
- **position** (select) — Which part of the image stays visible when cropped: 9 options from "Top left" to "Bottom right"; default "Center"
- **overlay** (color_background) — A tint/overlay color over the image to improve text readability; use the alpha channel to control strength
- **fixed** (checkbox, default false) — Enables parallax: the image stays in place while the page scrolls (not supported on most mobile devices)

## Parent context / nesting
This block does not accept nested child blocks. Both blk_flex-row and blk_flex-col explicitly list this block in their accepted-children schema, so it can be nested inside either of them. Note: this block has `"tag": null`, meaning it renders only a `<style>` tag, not a DOM element.

## Usage notes / gotchas
This block targets its parent container using the CSS `:has()` selector with a dynamically generated marker class (`bg-{block.id}`). It injects CSS rules directly into the page. The image is rendered at different resolutions for desktop (2000px) and mobile (1000px) to optimize performance. In design mode (when editing in Shopify), if no image is set, a dashed outline appears to show the block's bounds. Style the `#shopify-block-{{ block.id }}` selector directly — there is no inner wrapper div, so CSS overrides (including flex-sizing overrides when nested in blk_flex-row/blk_flex-col) must target that ID.

## Example
```json
{
  "type": "blk_background-image",
  "settings": {
    "image": "cdn://shop/...",
    "image_mobile": "cdn://shop/...",
    "position": "center",
    "overlay": "rgba(0, 0, 0, 0.4)",
    "fixed": false
  }
}
```
