# blk_form

## Purpose

Contact form. Fields and the submit button are child blocks, at any depth.

## Settings

| id | type | default | label |
|---|---|---|---|
| `form_name` | text |  | Form name |
| `success_message` | richtext |  | Success message |
| `gap` | range 0–60 step 2 px | `28` | Gap between items |
| `gap_mobile` | range 0–60 step 2 px | `24` | Gap between items (mobile) |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Required fields are marked and enforced; errors appear as text next to the field and focus moves to the first one.
- Server errors are listed in an alert and linked back to their fields. Success replaces the fields and takes focus.
- Without JavaScript the browser's own validation applies.

## Nesting

Accepts form fields, the submit button, flex containers, rich text, dividers, icon lists and buttons. Flex containers inside accept everything, so keep other forms out by hand.

## Notes

- Children cannot read the `form` object. The block publishes errors and kept values as JSON; the script matches them by field name.
- Shopify contact forms cannot receive files. Ask for a link instead (`url` field).
- Never nest another form inside (`blk_email-signup`, add to cart).
