# blk_policy

## Purpose

One of the native store policies.

## Settings

| id | type | default | label |
|---|---|---|---|
| `policy` | select: `shipping`, `refund`, `privacy`, `terms` | `shipping` | Policy |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- The policy brings its own headings; give the row or title around it a higher level.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Reads Settings > Policies, so pages never repeat or contradict them.
- Renders nothing when the policy is empty.
