# blk_background-image

## Purpose

Image behind the parent block's content.

## Settings

| id | type | default | label |
|---|---|---|---|
| `image` | image_picker |  | Image |
| `image_mobile` | image_picker |  | Image (mobile) (mobile) |
| `position` | select: `left top`, `center top`, `right top`, `left center`, `center`, `right center`, `left bottom`, `center bottom`, `right bottom` | `center` | Image position |
| `overlay_opacity` | range 0–90 step 5 % | `0` | Overlay strength |
| `overlay_color` | select: `shadow`, `background` | `shadow` | Overlay color |
| `prioritize` | checkbox | `false` | Prioritize loading |
| `fixed` | checkbox | `false` | Fixed while scrolling |

Shared settings: color scheme, visibility. See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Decorative: hidden from assistive tech. Put meaning in text.
- Use the overlay to keep text at 4.5:1; check the brightest part of the photo.
- "Fixed while scrolling" is desktop only and off for reduced motion.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Renders an absolutely positioned `<picture>`; the parent becomes its frame through `:has(> .blk-bg)`.
- `prioritize` makes it a discoverable LCP image.
- Replaces the old CSS background; `overlay` is now `overlay_opacity` plus `overlay_color`.
- Schema has `"tag": null`.
