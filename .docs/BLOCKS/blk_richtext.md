# blk_richtext

## Purpose
Renders a block of rich text (paragraphs and headings h1–h6) with per-tag font-size overrides, a brand font color, and independent desktop/mobile padding and alignment. Use it for body copy, headings, or eyebrow-style labels inside a layout container.

## Settings (schema)

### Richtext (header)
- `richtext` — `richtext`. The text content itself. Default `<p>Default text</p>`. Supports custom shorthand markers (see Usage notes) that get replaced with real HTML tags.
- `p_style` — `select` (`paragraph` / `eyebrow`). Renders `<p>` tags either as a normal paragraph or as uppercase, wide-letter-spaced "eyebrow" text. Default `paragraph`.
- `font_color` — `color`. Sets the block's text color and also overrides the sitewide `--color-brand-primary` CSS variable. Default `#5A6E3C`.

### Desktop settings (header)
- `font_size_p` — `range`, **min 0 / max 80 / step 1**, unit px. Font size for `<p>`. `0` = use theme default.
- `font_size_h1` through `font_size_h6` — `range`, **min 0 / max 80 / step 1**, unit px, each. Per-heading-level font size override. `0` = use theme default.
- `full_width` — `checkbox`. When on, the block spans 100% width and text-aligns per `alignment`; when off, width/alignment fall back to the parent's settings. Default `true`.
- `alignment` — `select` (`left` / `center` / `right`). Text alignment, only effective when `full_width` is on. Default `left`. Visible only when `full_width` is on.

### Paddings (header, desktop)
- `padding_top` — `range`, **min 0 / max 100 / step 2**, unit px. Default `0`.
- `padding_bottom` — `range`, **min 0 / max 100 / step 2**, unit px. Default `0`.
- `padding_left` — `range`, **min 0 / max 100 / step 2**, unit px. Default `0`.
- `padding_right` — `range`, **min 0 / max 100 / step 2**, unit px. Default `0`.

### Mobile settings (header)
- `full_width_mobile` — `select` (`default` / `on` / `off`). `default` = same as desktop `full_width`. Default `default`.
- `alignment_mobile` — `select` (`default` / `left` / `center` / `right`). `default` = same as desktop `alignment`. Only effective when mobile full-width is not `off`. Default `default`.
- `font_size_p_mobile` — `range`, **min 0 / max 80 / step 1**, unit px. `0` = use the desktop size (not the theme default).
- `font_size_h1_mobile` through `font_size_h6_mobile` — `range`, **min 0 / max 80 / step 1**, unit px, each. `0` = use the desktop size.

### Paddings (header, mobile)
- `padding_top_mobile` — `range`, **min 0 / max 100 / step 2**, unit px. Default `0`.
- `padding_bottom_mobile` — `range`, **min 0 / max 100 / step 2**, unit px. Default `0`.
- `padding_left_mobile` — `range`, **min 0 / max 100 / step 2**, unit px. Default `0`.
- `padding_right_mobile` — `range`, **min 0 / max 100 / step 2**, unit px. Default `0`.

**Note:** every setting on this block is a step-constrained `range` (or a `select`/`checkbox`/`color`/`richtext`). There are **no plain `number` settings anywhere in `blk_richtext`** — this is notably different from `blk_image`, where all the padding settings are plain `number` with no step. Do not assume `blk_richtext`'s paddings (step 2) match `blk_flex-row`/`blk_flex-col`'s paddings (plain `number`, no step) — they don't.

## Parent context / nesting
`blk_richtext` does not itself accept nested child blocks (no `"blocks"` key in its schema — it's a leaf block). Both `blk_flex-row.liquid` and `blk_flex-col.liquid` explicitly list `blk_richtext` in their accepted-children `"blocks"` schema array, so it can be placed as a child of either flex container.

## Usage notes / gotchas
- Content comes from the `richtext` setting type, rendered directly via `{{ block.settings.richtext }}` (already-sanitized HTML from Shopify's rich text editor), not a `text`/`textarea` field.
- The rich text output is post-processed with `replace` filters for a small custom shorthand: `::` → `<br>`, `u^`/`u%` → `<u>`/`</u>`, `~^`/`~$` → `<s>`/`</s>`, `s^`/`s$` → `<sup>`/`</sup>`, `b^`/`b$` → `<sub>`/`</sub>` (per the setting's own `info` text).
- Per-tag font sizes (`font_size_p`, `font_size_h1`…`h6`) default to `0`, which means "use the theme default" on desktop and "use the desktop size" on mobile (i.e. mobile doesn't fall back to the theme default directly — it cascades through the desktop value first).
- `p_style: eyebrow` uppercases `<p>` text with `letter-spacing: 0.12em` and `font-weight: 600`; if `font_size_p` is still `0` (unset), eyebrow text gets its own hardcoded fallback of `0.75rem` instead of the theme default.
- `full_width_mobile` and `alignment_mobile` use an explicit `default` sentinel value (not just falling back automatically) to mean "same as desktop" — the Liquid checks for `!= 'default'` before overriding the desktop-derived value.
- Style the `#shopify-block-{{ block.id }}` selector directly — there is no inner wrapper div.

## Example
```json
{
  "type": "blk_richtext",
  "settings": {
    "richtext": "<p>Handmade for your cat</p>",
    "p_style": "eyebrow",
    "font_color": "#5A6E3C",
    "font_size_p": 14,
    "full_width": true,
    "alignment": "center",
    "padding_top": 16,
    "padding_bottom": 16
  }
}
```
