# Conventions every `blk_*` block must meet

Target: WCAG 2.2 AA by default, whatever a merchant configures. A block that breaks a rule here is a bug.

## Structure

- Style `#shopify-block-{{ block.id }}` directly; no inner wrapper div. The wrapper is the flex item.
- When the root tag must be configurable, set `"tag": null` and render one root with
  `id="shopify-block-{{ block.id }}"`, `class="shopify-block"` and `{{ block.shopify_attributes }}` (see `blk_flex-col`).
- Render `blk-box-styles` first inside `{% style %}`. It owns `display`, scheme, padding, margin and border.
  The block's own rules must not set `display`, `padding` or `margin` on the wrapper.
- No inline `style=""`. Static CSS goes in `{% stylesheet %}`, per-instance values in `{% style %}` as custom properties.

## Semantics and headings

- Use the native element: `<a href>` to navigate, `<button>` to act, `<hr>` to separate, `<label>` for every field.
- A link without a URL renders `role="link" aria-disabled="true"` and no `href`. Never `href="#"`.
- Any block that renders a heading has a `heading_level` setting, separate from its visual size (`type_preset` or px).
- One `h1` per page, no skipped levels. Mobile and desktop copies of a title use the same level.
- Cards make only the title a link and stretch it with `::after`; nested links get `z-index: 1`.

## Names and alternatives

- Images: written alt, the file's alt, or an explicit `decorative` setting. Images beside a text link of the same name use `alt=""`.
- Repeated controls (ADD TO CART, ±) include the item name in visually hidden text or `aria-label`.
- `target="_blank"` links include `accessibility.new_window` in `.visually-hidden` text and `rel="noopener"`.
- Decorative shapes are `aria-hidden="true"`. ARIA only where no native element does the job.

## Focus, targets, motion

- Interactive elements carry `.blk-focus` (2px ring, 3px offset, from `blk-box-styles`).
- Put the ring on an unclipped element: `clip-path` and `overflow: hidden` cut outlines off.
- Every hover effect also plays on `:focus-visible`.
- Targets are at least 24×24px, 44×44px for primary controls. Fixed widths need `max-width: 100%` (320px reflow).
- Put transitions, animations and parallax inside `@media (prefers-reduced-motion: no-preference)`.
- Async results are announced in a `role="status"` element that is always in the DOM and never `display: none`.

## Color

- Colors come from the color scheme's custom properties only. No `color` or `color_background` settings, no hex values, no `:root` overrides.
- Every block has `inherit_color_scheme` (default on) and `color_scheme`. Never pin a scheme. Rows that only live inside their parent
  (`blk_icon-list-item`, `blk_product-spec`) inherit from it and have neither scheme nor spacing settings.
- To let merchants choose, offer roles from the scheme: accent (`--color-primary-button-background`), text, heading, border.
- Text needs 4.5:1 and UI shapes 3:1 in every scheme, hover included. Fix failing values in the scheme, not in the block.
- Scheme backgrounds may be transparent. A shape that must stay visible adds a tint of `--color-foreground-rgb`.

## Settings

- Order: content → Colors → Visibility → Border → (Semantics) → Desktop settings → Mobile settings.
- Paddings (all sides) and margins (top, bottom) are `number` with `_mobile` twins, last in each group. No step to violate.
- Sizes injected in CSS are ranges plus a unit select. Free text is escaped and never reaches a `clip-path`.
- `show_desktop` and `show_mobile` on every block. A hidden image must not download.
- Ranges need at least three steps, and rich text inside a preset must be literal HTML, not a `t:` key. Theme check
  misses both; Shopify rejects the file on upload.
- Keep to 40 settings where possible; theme check warns above that (`blk_richtext` has 42, `blk_flex-row` 41).

## Text and locales

- Schema strings use `t:blk.<names|content|settings|options|info|defaults|categories>.*` from `locales/en.default.schema.json`.
- Storefront strings use `| t`: reuse `accessibility.*` and `products.product.*`, otherwise add `blk.*` to `locales/en.default.json`.
- Only English is maintained for `blk.*`; other locales fall back to it. `MatchingTranslations` is off in `.theme-check.yml` for that reason.

## Forms

- Every control comes from `snippets/blk_field.liquid`: label, help and error are always linked to it.
- Errors are text next to the field, announced, with focus on the first one. Never color alone.
- Children cannot read `form`. The form block hands errors and kept values to fields by name.
- Never nest forms. Contact forms cannot receive files.

## Store data

- Metafields and metaobject fields render through `snippets/blk_metafield-value.liquid`, by type.
- An empty value renders nothing, heading and padding included, so templates can be wired before the data exists.
- Definitions live in `.docs/DATA-MODEL.md` and `.helpers/Data_Model/model.json`. Change both together.

## Dynamic sources

- Merchant content uses setting types that accept dynamic sources: `text`, `inline_richtext`, `richtext`, `url`,
  `image_picker`, `video`, `product`, `collection`, `article`, `blog`, `page`, `metaobject`.
  Never `textarea`, `html` or `liquid` for content.
- Blank is normal: an unset or empty source renders nothing on the storefront and a `.blk-empty` hint in the editor.
- Resource settings fall back to the closest resource: `block.settings.product | default: closest.product`.
- `escape` text values; output `richtext` as is. Do not assume richtext contains only `<p>` and `<h*>`.
- No logic may depend on the literal value of a content setting.

## Nesting lists

- Containers accept every block through `@theme`. The named entries next to it only choose what the block picker
  recommends first; the rest stays under "Show all". Removing a name never breaks nesting.
- `blocks/blk_flex-col.liquid` is the source of truth for that list. `blk_flex-row` mirrors it, so change both together.
- Template JSON stores block types by file name: renaming a file drops its instances.

## Before calling a block done

- `shopify theme check` shows no errors and no new warnings for the file. CI (`.github/workflows/theme-check.yml`) fails on errors.
- Keyboard-only pass, 320px pass, 200% zoom pass, reduced-motion pass.
- Its doc in this folder has the current settings and an Accessibility section.
