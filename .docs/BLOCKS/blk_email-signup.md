# blk_email-signup

## Purpose

Newsletter signup: one email field and a button.

## Settings

| id | type | default | label |
|---|---|---|---|
| `label` | text | `Email address` | Label |
| `hide_label` | checkbox | `false` | Hide label |
| `placeholder` | text |  | Placeholder |
| `button_label` | text | `Sign up` | Button label |
| `style` | select: `cat`, `box` | `cat` | Field style |
| `button_style` | select: `icon`, `cat-1`, `cat-2`, `primary`, `secondary` | `cat-1` | Button style |
| `layout` | select: `stacked`, `inline` | `stacked` | Layout |
| `max_width` | range 200–1000 step 10 px | `400` | Max width |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- The label is always in the DOM. Errors and success are announced.
- The arrow button keeps "Sign up" as its accessible name.

## Nesting

No children. Never inside `blk_form`.

## Notes

- Creates a customer tagged `newsletter`.
- Replaces the customized native `email-signup` block, which is back to stock Horizon.
