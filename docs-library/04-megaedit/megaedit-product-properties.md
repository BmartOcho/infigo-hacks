---
title: "MegaEdit Product Properties | ID:ME_005"
source: "infigo-academy"
url: "https://academy.infigo.net/p/308/megaedit-product-properties-idme_005"
type: "tutorial"
date: "2022-11-21"
tags: [megaedit, product-properties, page-count, booklet, price-per-page, batch-source, preview, page-splits, output-megascript]
relevance: "high"
---

## Summary
Walks through the Product Properties tab of a MegaEdit product: page limits, booklet layout, spreads output, per-page pricing, discounts, flags, preview type, batch source (CSV upload), page splits and output MegaScript. Product-admin settings, not stored in the MEX template.

## Key takeaways
- Location: `Catalogue > Product Types > MegaEdit > MegaEdit Products > Edit > Product Properties` tab. Click `Save` or `Save and continue edit` at the top.
- Min / max number of pages: page quantity limits. For a fixed page count set both to the same value. Default seen is 2 and 2; min 1 / max 3 lets users start with 1 page and add up to 3.
- `Book layout` toggle: whether the product is a booklet; controls layout behaviour.
- `Output as spreads`: how the output PDF is built; for booklets choose a cover option, otherwise single pages.
- `Insert Price Per Page`: tiered per-page pricing (quantity less than X, price per page); mainly for booklets with dynamic page counts.
- `Insert Discount`: automatic discount by quantity for booklet/photobook; not shown as a separate discount in the basket. Docs suggest coupon codes instead so usage can be tracked.
- Flag `Ignore MegaEdit pricing for this product`: reverts to standard Infigo pricing from Product Variant settings. MegaEdit pricing (price tiers, factors on canvas/output type) applies as soon as saved.
- Preview type: no preview or `Standard Preview`.
- `Batch source`: lets the customer upload a variable data file; example value `CSVPlugin` (customer uploads a CSV). Use case: business cards for multiple people.
- `Page splits`: output a single product as multiple PDFs (e.g. cover PDF and inside spreads PDF).
- `Output MegaScript`: script run on the product before output goes to the printer (e.g. rotate the output).
- Other flags exist in the list; they are covered in other tutorials.

## Related
[[megaedit-canvas]], [[megaedit-output-type]], [[megaedit-batch-csv-upload]], [[megaedit-scripts-config]], [[megaedit-pricing-script-item-properties]]
