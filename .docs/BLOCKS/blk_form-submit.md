# blk_form-submit

## Purpose

Submit button for `blk_form`: cat shape or plain.

## Settings

| id | type | default | label |
|---|---|---|---|
| `label` | text | `Send message` | Label |
| `style` | select: `cat-1`, `cat-2`, `primary`, `secondary` | `cat-1` | Style |
| `label_size` | range 12–20 step 1 px | `16` | Text size |
| `animate_tail` | checkbox | `true` | Wag tail on hover |
| `width_unit` | select: `%`, `px` | `px` | Width unit |
| `width_percent` | range 10–100 step 5 % | `100` | Width |
| `width_px` | range 120–600 step 5 px | `195` | Width |

Shared settings: color scheme, visibility, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- A real `<button type="submit">` with the same focus ring and reduced-motion rules as the cat buttons.

## Nesting

Inside `blk_form`. Outside a form it does nothing.

## Notes

- Uses `blk_cat-shape` or `blk_button` with `type: 'submit'`.
