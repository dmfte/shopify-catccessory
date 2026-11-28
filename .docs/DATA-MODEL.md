# Custom data model

Source of truth: `.helpers/Data_Model/model.json`. `setup.py` next to it creates what is missing and skips what exists.

## Run it

Only through `/shop-catccessory`, because it writes to the store.

- `python3 .helpers/Data_Model/setup.py`: preview. Reads the store, writes nothing.
- Add `--apply` to create the definitions, and `--entries` to also create the three milestones.

- `--skip-metaobjects` leaves out what needs the metaobject scopes.

Scopes needed on top of the current ones: the four metaobject scopes and `read_files`. Re-auth replaces scopes, so always pass the full list:
`read_products,write_products,read_themes,write_themes,read_content,write_content,read_online_store_navigation,write_online_store_navigation,read_metaobject_definitions,write_metaobject_definitions,read_metaobjects,write_metaobjects,read_files,read_legal_policies`.

## Metaobjects

| Type | Fields | Own page | Used by |
|---|---|---|---|
| `material` | `name`, `summary`, `description`, `image` | `/pages/materials/…` | `templates/metaobject/material.json`, product specs |
| `job_opening` | `title`, `team`, `location`, `schedule`, `description`, `apply_url`, `position` | `/pages/careers/…` | Careers roles, `templates/metaobject/job_opening.json` |
| `milestone` | `year`, `title`, `text`, `image`, `position` | no | Meow Story |
| `testimonial` | `author`, `quote`, `detail`, `rating` (1 to 5), `image`, `position` | no | Homepage |
| `customer_photo` | `caption`, `image`, `link`, `position` | no | Homepage |
| `faq_item` | `question`, `answer`, `position` | no | Ready for the accordion layout; the FAQ page uses accordion blocks today |

## Metafields

| Owner | Key | Type | Used by |
|---|---|---|---|
| Product | `custom.materials` | list of `material` | `blk_product-specs` |
| Product | `custom.dimensions`, `custom.cat_size_range` | single line text | `blk_product-specs` |
| Product | `custom.care` | multi-line text | `blk_product-specs` |
| Product | `custom.pairs_with` | list of products | `blk_product-references` |
| Product | `custom.short_description` | multi-line text (already defined) | `blk_product-card` |
| Product | `reviews.rating`, `reviews.rating_count` | standard | `blk_rating` |
| Collection | `custom.banner` | image | `blk_metafield` |
| Collection | `custom.seo_copy` | rich text | `blk_metafield` |
| Article | `custom.reading_time` | integer, computed when empty | `blk_metafield` |
| Article | `custom.related_products` | list of products | `blk_product-references` |

## Until the data exists

- Careers shows the "no open roles" text, Meow Story its original cards.
- Homepage testimonials and customer photos, product specs, ratings, pairs, collection banner and copy render nothing.
- Testimonials, roles and photos are not seeded: they must be real.
