# blk_richtext

## Purpose

Paragraphs and headings with theme presets, px sizes and scheme-bound text color.

## Settings

| id | type | default | label |
|---|---|---|---|
| `richtext` | richtext | `<p>Default text</p>` | Text |
| `heading_level` | select: `auto`, `h1`, `h2`, `h3`, `h4`, `h5`, `h6`, `p` | `auto` | Heading level |
| `type_preset` | select: `default`, `paragraph`, `h1`, `h2`, `h3`, `h4`, `h5`, `h6` | `default` | Text style |
| `p_style` | select: `paragraph`, `eyebrow` | `paragraph` | Use paragraphs as |
| `text_color` | select: `accent`, `text`, `heading` | `accent` | Text color |
| `font_size_p` | range 0–80 step 1 px | `0` | Font size: paragraph |
| `font_size_h1` | range 0–80 step 1 px | `0` | Font size: H1 |
| `font_size_h2` | range 0–80 step 1 px | `0` | Font size: H2 |
| `font_size_h3` | range 0–80 step 1 px | `0` | Font size: H3 |
| `font_size_h4` | range 0–80 step 1 px | `0` | Font size: H4 |
| `font_size_h5` | range 0–80 step 1 px | `0` | Font size: H5 |
| `font_size_h6` | range 0–80 step 1 px | `0` | Font size: H6 |
| `full_width` | checkbox | `true` | Full width |
| `alignment` | select: `left`, `center`, `right` | `left` | Text alignment |
| `full_width_mobile` | select: `default`, `on`, `off` | `default` | Full width (mobile) |
| `alignment_mobile` | select: `default`, `left`, `center`, `right` | `default` | Text alignment (mobile) |
| `font_size_p_mobile` | range 0–80 step 1 px | `0` | Font size: paragraph (mobile) |
| `font_size_h1_mobile` | range 0–80 step 1 px | `0` | Font size: H1 (mobile) |
| `font_size_h2_mobile` | range 0–80 step 1 px | `0` | Font size: H2 (mobile) |
| `font_size_h3_mobile` | range 0–80 step 1 px | `0` | Font size: H3 (mobile) |
| `font_size_h4_mobile` | range 0–80 step 1 px | `0` | Font size: H4 (mobile) |
| `font_size_h5_mobile` | range 0–80 step 1 px | `0` | Font size: H5 (mobile) |
| `font_size_h6_mobile` | range 0–80 step 1 px | `0` | Font size: H6 (mobile) |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- `heading_level` sets the real tag of every heading in the block; the look stays as written.
- Use one Heading 1 per page. Give mobile and desktop copies of a title the same level.
- `p` ("Not a heading") turns decorative big text into a paragraph.
- Text color roles come from the scheme, so contrast is controlled there.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Shorthand markers: `::` break, `u^…u%` underline, `~^…~$` strike, `s^…s$` superscript, `b^…b$` subscript.
- Headings get the classes `hN blk-rt-hN`; px sizes target `blk-rt-hN`, the level written in the editor.
- Px sizes win over `type_preset`. Mobile size 0 uses the desktop size.
- Accepts a rich text dynamic source.
