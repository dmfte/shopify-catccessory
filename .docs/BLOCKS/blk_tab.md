# blk_tab

## Purpose

One panel of `blk_tabs`.

## Settings

| id | type | default | label |
|---|---|---|---|
| `title` | text | `Tab` | Title |
| `heading_level` | select: `h2`, `h3`, `h4`, `h5`, `h6`, `p` | `h3` | Title level |
| `richtext` | richtext | `<p>Add your text here.</p>` | Text |

Shared settings: color scheme, visibility, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Becomes a `tabpanel` named by its tab. The heading is kept for the no-JavaScript view.

## Nesting

Accepts every block (`@theme`, `@app`).

## Notes

- Schema has `"tag": null`.
