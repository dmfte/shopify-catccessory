# blk_cat-input-1

## Purpose

Cat-shaped text field, the standalone form of the cat style of `blk_form-field`.

## Settings

| id | type | default | label |
|---|---|---|---|
| `label` | text | `Your message` | Label |
| `show_label` | checkbox | `false` | Show label |
| `placeholder` | text | `Your text here` | Placeholder |
| `input_type` | select: `text`, `email`, `search` | `text` | Field type |

Shared settings: color scheme, visibility, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Always labelled; `show_label` only hides the label visually.
- The placeholder is an example, never the label.
- Focus ring on the unclipped control.
- `email` sets the keyboard and `autocomplete="email"`.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Markup lives in `snippets/blk_field.liquid`. Submitted like any field when inside `blk_form`.
- Without `clip-path: shape()` the field shows a plain underline.
