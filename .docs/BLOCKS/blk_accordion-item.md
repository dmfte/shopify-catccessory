# blk_accordion-item

## Purpose

One row of `blk_accordion`.

## Settings

| id | type | default | label |
|---|---|---|---|
| `title` | text | `Question` | Title |
| `heading_level` | select: `h2`, `h3`, `h4`, `h5`, `h6`, `p` | `h3` | Title level |
| `type_preset` | select: `default`, `paragraph`, `h1`, `h2`, `h3`, `h4`, `h5`, `h6` | `default` | Title style |
| `richtext` | richtext | `<p>Add your text here.</p>` | Text |
| `open_by_default` | checkbox | `false` | Open by default |

Shared settings: color scheme, visibility, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- The title is a heading inside `<summary>`; set its level.
- The icon is decorative. The summary is at least 44px tall.

## Nesting

Accepts every block (`@theme`, `@app`) after its rich text.

## Notes

- Markup lives in `snippets/blk_accordion-item.liquid`, shared with the metaobject list.
