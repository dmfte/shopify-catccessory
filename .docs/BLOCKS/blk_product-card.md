# blk_product-card

## Purpose

Product card with image, title, description, price, optional cat button and add to cart.

## Settings

| id | type | default | label |
|---|---|---|---|
| `product` | product |  | Product |
| `order_image` | select: `1`, `2`, `3`, `4` | `1` | Image position |
| `order_title` | select: `1`, `2`, `3`, `4` | `2` | Title position |
| `order_description` | select: `1`, `2`, `3`, `4` | `3` | Description position |
| `order_price` | select: `1`, `2`, `3`, `4` | `4` | Price position |
| `image_override` | image_picker |  | Image |
| `title_override` | text |  | Title |
| `description_override` | richtext |  | Description |
| `use_short_description` | checkbox | `true` | Use short description metafield |
| `heading_level` | select: `h2`, `h3`, `h4`, `h5`, `h6`, `p` | `h3` | Title level |
| `type_preset` | select: `default`, `paragraph`, `h1`, `h2`, `h3`, `h4`, `h5`, `h6` | `default` | Title style |
| `show_compare_at` | checkbox | `true` | Show strikethrough price |
| `show_discount_pill` | checkbox | `false` | Show discount pill |
| `discount_pill_text` | text | `SALE` | Discount pill text |
| `gap` | range 0–60 step 2 px | `8` | Gap between elements |
| `clickable` | checkbox | `false` | Make the whole card clickable |
| `show_shop_now` | checkbox | `false` | Show cat button |
| `shop_now_label` | text | `SHOP NOW` | Cat button label |
| `shop_now_full_width` | checkbox | `false` | Full-width cat button |
| `show_atc` | checkbox | `false` | Show add to cart |
| `show_qty_selector` | checkbox | `true` | Show quantity selector |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Only the title is a link; `clickable` stretches it over the card.
- Title level is configurable (default h3). Image alt is dropped when it repeats the title.
- Prices carry hidden "Regular price" and "Sale price" labels.
- Quantity and add-to-cart controls include the product name; targets are 44px.
- Add to cart is announced in a status region, errors included.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Uses the picked product, else `closest.product`.
- The cat button in a clickable card is decorative; elsewhere it is a link.
- Submits through the theme's cart routes and fires `CartAddEvent`, so the icon and drawer update.
- No variant picker: it adds the first available variant.
