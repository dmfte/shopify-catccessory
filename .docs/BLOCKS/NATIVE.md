# What stays native, and why

The pitch is a custom block system, not a rewrite of Horizon. A native part is replaced when a design needs
layouts it cannot produce, and kept when it carries tested behavior that a rewrite would only risk.

| Part | Decision | Why |
|---|---|---|
| Cart page and cart drawer | Native | Totals, discounts, notes, taxes and error states are checkout-critical and already accessible. The design needs no change beyond color schemes. |
| Accelerated checkout, local pickup, payment terms | Native | Rendered or constrained by Shopify. |
| Collection filters, sorting, pagination | Native | Faceted search with section rendering, history and focus handling. The grid, hero and promo tiles around it are `blk_*`. |
| Predictive search | Native | Same reason: async results and combobox keyboard behavior. |
| Header, mega menu, menu drawer, localization | Native | Focus trapping and disclosure patterns are tested. Branding is done through settings. |
| Variant selection logic and product form | Native JS, `blk_*` markup | S5 blocks reuse the theme's components and events. |
| Page content (hero, editorial, cards, forms, FAQ) | `blk_*` | Native blocks cannot produce the designs. |
| Footer columns, email signup, breadcrumbs | `blk_*` | Simple markup, design-driven. |
| Product, collection, search, blog, article, 404 layouts | `blk_*` | Layout is custom; the native parts above are embedded where listed. |
| Gift card, password form, customer accounts | Native | Platform pages. Only the password page's layout is rebuilt (S6). |

Consequence for the board: S6 `blk_ cart blocks` can be closed, and S6 `blk_ collection grid and filters`
shrinks to the grid and the layout around native filters.
