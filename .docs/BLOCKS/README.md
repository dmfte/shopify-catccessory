# Theme blocks (`blk_*`)

Index of this theme's custom blocks (`blocks/blk_*.liquid`). Read this first, then only the doc of the block you need.

- [CONVENTIONS](CONVENTIONS.md): rules every block meets. Read before building or editing one.
- [NATIVE](NATIVE.md): what stays native Horizon, and why.

## Blocks

Layout and text

- [blk_flex-col](blk_flex-col.md): vertical layout container
- [blk_flex-row](blk_flex-row.md): horizontal layout container, stacks on mobile
- [blk_richtext](blk_richtext.md): paragraphs and headings
- [blk_divider](blk_divider.md): horizontal line
- [blk_icon-list](blk_icon-list.md) with [blk_icon-list-item](blk_icon-list-item.md): icon or numbered list
- [blk_accordion](blk_accordion.md) with [blk_accordion-item](blk_accordion-item.md): disclosure rows
- [blk_tabs](blk_tabs.md) with [blk_tab](blk_tab.md): tabs
- [blk_carousel](blk_carousel.md): carousel of any blocks

Media

- [blk_image](blk_image.md): responsive image
- [blk_background-image](blk_background-image.md): image behind the parent block's content
- [blk_video](blk_video.md): uploaded, YouTube or Vimeo video

Actions and forms

- [blk_button](blk_button.md): plain button, text link or icon button
- [blk_button-cat-1](blk_button-cat-1.md): cat-shaped link, 40px tall
- [blk_button-cat-2](blk_button-cat-2.md): cat-shaped link, 60px tall
- [blk_form](blk_form.md) with [blk_form-field](blk_form-field.md) and [blk_form-submit](blk_form-submit.md): contact form
- [blk_cat-input-1](blk_cat-input-1.md): cat-shaped text field
- [blk_email-signup](blk_email-signup.md): newsletter signup

Products and articles

- [blk_product-card](blk_product-card.md): product card with optional add to cart
- [blk_collection-card](blk_collection-card.md): collection card
- [blk_blog-card](blk_blog-card.md): one article card
- [blk_blog-carousel](blk_blog-carousel.md): carousel of article cards

Store data (see [DATA-MODEL](../DATA-MODEL.md))

- [blk_metaobject-list](blk_metaobject-list.md): repeater over any metaobject type
- [blk_metafield](blk_metafield.md): one metafield or metaobject field
- [blk_product-specs](blk_product-specs.md) with [blk_product-spec](blk_product-spec.md): specifications
- [blk_product-references](blk_product-references.md): product cards from a metafield
- [blk_rating](blk_rating.md): star rating
- [blk_policy](blk_policy.md): a native store policy

## Shared snippets

- `blk-box-styles`: visibility, scheme, padding, margin, border, plus `.blk-focus` and `.blk-empty`
- `blk-scheme-vars`: a scheme's custom properties, scoped to a selector
- `blk_cat-shape`: the cat silhouette with poses, states and fallback
- `blk_blog-card`: article card markup
- `blk_accordion-item`: disclosure row
- `blk_button`: plain button, link or submit
- `blk_carousel`: track, arrows and script
- `blk_field`: labelled form control
- `blk_icon`: line icons
- `blk_metafield-value`: any metafield by its type
- `blk_stars`: decorative star row

## Nesting

Both flex containers accept every block through `@theme`. Their named lists only set what the picker recommends;
`blk_flex-col` is the source of truth. Parents with their own child type (`blk_accordion`, `blk_tabs`, `blk_icon-list`, `blk_product-specs`, `blk_blog-carousel`) accept only that type; `blk_form` has its own list.

## Paddings and margins

All blocks use plain `number` settings, so any integer is valid. Other sizes are ranges: check `step` before writing JSON.
