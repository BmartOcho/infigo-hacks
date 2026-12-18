---
title: "MegaEdit Output Type | ID:ME_004"
source: "infigo-academy"
url: "https://academy.infigo.net/p/306/megaedit-output-type-idme_004"
type: "tutorial"
date: "2022-11-21"
tags: [megaedit, output-type, bleed, covers, spine, gutter, margins, price-factor, weight-factor]
relevance: "high"
---

## Summary
Documents every option of a MegaEdit Output Type: bleed, covers, gutter, spine, margins, and price/weight factors. An output type is one of the three core resources of a MegaEdit product and decides how the output PDF is built (single page, multipage, booklet with cover and spine).

## Key takeaways
- Path: `Catalogue > Product Types > MegaEdit > MegaEdit Output Types > Create`. Assign per product at `Edit > Output Types` tab, then `Save changes`.
- Basics: `Name` (shown in the output type list on the dynamic product properties tabs), `Description` (admin-only), `Bleed` (main bleed; for booklets the inside-page bleed), `Unit` (Inches, Pts, Cm, Mm).
- Cover settings: `Use Covers`; `Cover differences` (extra height x width on the cover, e.g. hardcover); `Cover Wrap` (extra wrap folding inside the cover); `Edit cover inside pages` (if unticked the inside cover pages are greyed and anything on them does not print); `Separate cover pages front and back` (covers as single pages instead of spreads: single front cover, spreads, single back cover; an extra tickbox swaps front/back when using a spread output cover).
- Gutter: `Gutter` adds size to inside pages only, at the binding edges of the final output. `Upload a gutter image` (jpg/png) used on the final output PDF.
- Spine: `Additional width the cover adds to the spine` (added on top of the micron-thickness calculation; 0.4 mm page block plus 10 mm gives 10.4 mm), `Minimal spine width` (floor when end user deletes pages), `Duplex Printing` (spine calc only: 40 pp duplex calculates as 20), `Spine Tiers` (`Insert` page-count steps, e.g. up to 20 pp = 10 mm, to 32 pp = 20 mm, 40 pp = 30 mm, instead of per-spread growth).
- Margins: guidance only, not printed. Green by default; colour changeable by admins only under product options in the editor.
- Price and weight factors per output type are multipliers: 1.5 = 50% more, 1.25 = 25% more, 0.5 = 50% less. Weight factor adds weight to the output; matters for shipping-by-weight accuracy.
- Output type, canvas and stock together clear the product's Issues flag.

## Related
[[megaedit-canvas]], [[megaedit-stock]], [[product-prep-work]]
