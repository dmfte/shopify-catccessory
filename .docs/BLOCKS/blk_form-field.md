# blk_form-field

## Purpose

One labelled field: text, email, phone, link, number, date, long text, dropdown, pills, checkboxes or a single checkbox.

## Settings

| id | type | default | label |
|---|---|---|---|
| `field_type` | select: `text`, `email`, `tel`, `url`, `number`, `date`, `textarea`, `select`, `choices`, `checkboxes`, `checkbox` | `text` | Field type |
| `label` | text | `Label` | Label |
| `hide_label` | checkbox | `false` | Hide label |
| `checkbox_label` | richtext |  | Checkbox text |
| `field_purpose` | select: `custom`, `name`, `body` | `custom` | Used for |
| `choices` | text |  | Options |
| `placeholder` | text |  | Placeholder |
| `help` | text |  | Help text |
| `required` | checkbox | `false` | Required |
| `rows` | range 2–12 step 1 | `6` | Lines |
| `style` | select: `box`, `cat` | `box` | Style |

Shared settings: color scheme, visibility, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- The label is always in the DOM; `hide_label` only hides it visually.
- Pills and checkboxes are native inputs in a `fieldset` with a `legend`. The input covers the pill, so it is the real target.
- Help and error text are linked with `aria-describedby`. Errors use text and a thicker border, not color alone.
- Name, email and phone set `autocomplete`.

## Nesting

Inside `blk_form`, directly or in flex containers.

## Notes

- Markup lives in `snippets/blk_field.liquid`.
- The submitted name is the label, except name, email, phone and main message. Give every field in a form its own label.
- The cat style works on single-line fields; other types fall back to the box.
