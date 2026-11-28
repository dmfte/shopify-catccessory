# blk_image

## Purpose

Responsive image with separate desktop and mobile sources and an optional link.

## Settings

| id | type | default | label |
|---|---|---|---|
| `image` | image_picker |  | Image |
| `image_mobile` | image_picker |  | Image (mobile) (mobile) |
| `decorative` | checkbox | `false` | Decorative image |
| `alt` | text |  | Alt text |
| `link` | url |  | Link |
| `open_in_new_tab` | checkbox | `false` | Open link in new tab |
| `object_fit` | select: `cover`, `contain` | `cover` | Fit |
| `object_position` | select: `left top`, `center top`, `right top`, `left center`, `center`, `right center`, `left bottom`, `center bottom`, `right bottom` | `center` | Image position |
| `prioritize` | checkbox | `false` | Prioritize loading |
| `width` | select: `fill`, `fit`, `custom` | `fill` | Width |
| `custom_width` | text | `100%` | Custom width |
| `max_width` | text |  | Max width |
| `min_width` | text |  | Min width |
| `desktop_share` | select: `auto`, `half`, `third`, `quarter` | `auto` | Share of the screen on desktop |
| `min_height` | range 0–800 step 20 px | `0` | Minimum height |
| `width_mobile` | select: `default`, `fill`, `fit`, `custom` | `default` | Width (mobile) |
| `custom_width_mobile` | text |  | Custom width (mobile) |
| `max_width_mobile` | text |  | Max width (mobile) |
| `min_width_mobile` | text |  | Min width (mobile) |
| `min_height_mobile` | range 0–800 step 20 px | `0` | Minimum height (mobile) |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Choose: alt text, the file's own alt, or `decorative`. The editor warns when none applies.
- `decorative` is ignored when the image is a link, because the link needs a name.
- Focus ring is outside the rounded picture, so it is never clipped.
- New-tab links are announced.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Only a mobile image: hidden on desktop and nothing is downloaded there. Only a desktop image: used everywhere.
- `sizes` comes from the width settings; set `desktop_share` when the image sits in a column.
- `prioritize` loads eagerly with high priority. Use it once per page.
- `min_height_mobile` overrides the minimum height on mobile; 0 uses the desktop one.
