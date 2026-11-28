# blk_cat-input-1

## Purpose
Renders a single-line text input whose background is clipped into a cat-shaped silhouette via CSS `clip-path: shape(...)`, with the input field itself sitting on top. Use it where a cat-shaped input control is wanted (e.g. an email/search field styled to match the cat-button family). It has no configurable settings — it's a fixed, non-parameterized block.

## Settings (schema)
None. The `{% schema %}` block only defines `"name"` and a single no-settings `"presets"` entry — there is no `"settings"` array at all, so nothing is editable from the theme editor for this block.

## Parent context / nesting
This block does not declare a `"blocks"` key — it accepts no nested children (it's a leaf, and has no content to nest into anyway).
**Asymmetric parent acceptance, confirmed by reading both files directly:** `blk_flex-row.liquid` explicitly lists `blk_cat-input-1` in its accepted-children `"blocks"` schema array, but `blk_flex-col.liquid` does **not** — this block can only be dropped into a `blk_flex-row`, not a `blk_flex-col`.

## Usage notes / gotchas
- **Deviates from this theme's usual block convention**: every other `blk_` block in this project renders `block.shopify_attributes` on a single root element (typically styled via `#shopify-block-{{ block.id }}`, no inner wrapper div). This block does neither — it has a static `<div class="cat-input-1">` wrapper with a hardcoded, non-block-scoped class, and `block.shopify_attributes`/`block.id` are not referenced anywhere in the file. Practically: since there's no per-instance ID or settings, multiple instances on a page share identical CSS and cannot be styled independently without editing this file directly; the lack of `block.shopify_attributes` may also mean the theme editor's usual "select/highlight this block" affordance doesn't attach to it the way it does for other blocks — verify in the editor before relying on it.
- The cat silhouette is a single hardcoded `clip-path: shape(...)` path (no CSS custom properties, no hover/waggle animation, no per-block width variable like the `blk_button-cat-*` blocks) — the shape's horizontal "body" segment is stretched with `hline by calc(100% - 30px)` / `hline by calc(-1 * (100% - 30px))`, hardcoded to 100% of the parent, not driven by any `width` setting since none exists.
- The `<input>` inside has a hardcoded placeholder-like value `"Your text here"` (a real `value`, not a `placeholder`) and no `name`/`id` attribute — it won't submit meaningfully inside a `<form>` as-is; treat this as a visual/prototype input rather than a wired-up form field.
- Because there are no desktop/mobile-specific settings, there's nothing here to check against the project's range-vs-plain-number step gotcha — it simply doesn't apply to this block.

## Example
```json
{
  "type": "blk_cat-input-1"
}
```
No `settings` key is needed (or possible) — this block takes none.
