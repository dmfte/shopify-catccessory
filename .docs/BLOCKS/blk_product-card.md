# blk_product-card

## Purpose
Renders a complete, self-contained product card (image, title, description, price, optional SHOP NOW button, optional add-to-cart form) as a droppable theme block. Use this when a merchant needs to place/reorder a product card inside a flex layout via the theme editor, as opposed to any section-level `product-card.liquid` or internal `_product-card.liquid`/`_product-card-gallery.liquid`/`_product-card-group.liquid` snippets that may exist in this repo for other rendering paths (e.g. collection grids) — this block does not call any of those.

## Settings (schema)
- (ungrouped, top of list)
  - `product` — `product`: product picker; the card's data source (image/title/price/description all derive from this unless overridden below).
- **Element order** (header; info: "If two elements share a position, they render in the default order")
  - `order_image` — `select` (1/2/3/4, default `"1"`): position of the image in the stack.
  - `order_title` — `select` (1/2/3/4, default `"2"`): position of the title.
  - `order_description` — `select` (1/2/3/4, default `"3"`): position of the description.
  - `order_price` — `select` (1/2/3/4, default `"4"`): position of the price row.
- **Overrides** (header; info: "Leave empty to use the product's own data")
  - `image_override` — `image_picker`: replaces the product's featured image when set.
  - `title_override` — `text`: replaces the product title when set (falls back to `product.title`).
  - `description_override` — `richtext`: replaces the description block when set.
  - `use_short_description` — `checkbox` (default `true`): when no override is set, prefers `product.metafields.custom.short_description` over `product.description`.
- **Price** (header)
  - `show_compare_at` — `checkbox` (default `true`): shows strikethrough compare-at price; hidden automatically when compare-at isn't greater than price.
  - `show_discount_pill` — `checkbox` (default `false`): shows a pill badge next to price.
  - `discount_pill_text` — `text` (default `"SALE"`, `visible_if` show_discount_pill): pill label text.
- **Card** (header)
  - `gap` — **`range`, min `0`, max `60`, step `2`, unit `px`, default `8`** — gap between stacked elements. This is a step-constrained range: only even integers 0–60 are valid.
  - `clickable` — `checkbox` (default `false`): wraps the whole card in an `<a>` to the product page instead of a `<div>`.
  - `show_shop_now` — `checkbox` (default `false`): shows the cat-shaped SHOP NOW button/link.
  - `shop_now_label` — `text` (default `"SHOP NOW"`, `visible_if` show_shop_now): button label.
  - `shop_now_full_width` — `checkbox` (default `false`, `visible_if` show_shop_now): stretches the cat button to fill the card width (body path extended via JS, proportions preserved).
  - `show_atc` — `checkbox` (default `false`): shows the add-to-cart form.
  - `show_qty_selector` — `checkbox` (default `true`, `visible_if` show_atc): shows a quantity stepper in the ATC form.

No other numeric/padding settings exist on this block — `gap` is the only `range`/step-constrained setting, and there are no plain `number` settings to confuse it with.

## Parent context / nesting
No `"blocks"` key in the schema — this is a fixed-markup leaf block; it does not accept nested child blocks of its own. I already confirmed by reading blk_flex-row.liquid and blk_flex-col.liquid that BOTH explicitly accept blk_product-card in their own accepted-children schema array, so it's droppable into either flex container.

## Usage notes / gotchas
- Product source: entirely from the `product` setting (a product picker), not from template/collection context — this block does not implicitly render "the current product" on a product template.
- No delegation to sub-snippets: this file contains **zero** `{% render %}`/`{% include %}` calls. Image, title, description, price, and the add-to-cart form are all built inline in this file via `capture` blocks — it does **not** call `price.liquid`, `swatches.liquid`, `variant-picker.liquid`, `add-to-cart.liquid`, `quantity.liquid`, `product-title.liquid`, `_product-card.liquid`, `_product-card-gallery.liquid`, or `_product-card-group.liquid`. To change how price/gallery/variant/ATC/quantity behave for *this* block, edit `blk_product-card.liquid` directly — those other files are separate rendering paths and won't affect it.
- No variant picker or swatches: variant selection is implicit — it uses `product.selected_or_first_available_variant | default: product.variants.first` and posts a single hidden `variant.id`. There is no swatch/option UI; for products with multiple variants, only the first/selected variant is addable from the card.
- No gallery/hover-swap: only a single image is shown (`image_override` or `product.featured_image`); there's no hover-to-swap-image or gallery behavior.
- Sold-out handling: the ATC button becomes `disabled` and reads "SOLD OUT" when `variant.available` is false; there is no separate sold-out badge overlay on the image.
- Sale/compare-at badge: `show_compare_at` only renders the strikethrough price when `compare_at > product.price`; there's a separate opt-in `discount_pill_text` pill (not automatic from compare-at).
- Element order settings (`order_image`/`order_title`/`order_description`/`order_price`) let merchants reorder the four stacked pieces independently; ties fall back to the default order (image, title, description, price).
- SHOP NOW button is a hardcoded cat-shaped clip-path button (same family as `blk_button-cat`); full-width mode extends the SVG-path body segment via JS `ResizeObserver` so the cat's proportions never distort — height is otherwise fixed and width only changes via that path segment, never via CSS transforms.
- Design-mode affordance: shows an empty-state placeholder ("Select a product" / "Product image") when no product/image is chosen, but only inside `request.design_mode`.
- Style the `#shopify-block-{{ block.id }}` selector directly — there is no inner wrapper div.

## Example
```json
{
  "type": "blk_product-card",
  "settings": {
    "product": "cat-scratching-post",
    "order_image": "1",
    "order_title": "2",
    "order_price": "3",
    "order_description": "4",
    "use_short_description": true,
    "show_compare_at": true,
    "gap": 8,
    "clickable": false,
    "show_shop_now": true,
    "shop_now_label": "SHOP NOW",
    "show_atc": false
  }
}
```
