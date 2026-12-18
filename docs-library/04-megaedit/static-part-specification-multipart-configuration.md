---
title: "Static Part Specification (MultiPart Configuration)"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2221/static-part-specification-multipart-configuration"
type: "tutorial"
date: "unknown"
tags: [multipart, configuration-xml, static-part, static-pdf-product, pdf-merge]
relevance: "medium"
---

## Summary
How to append a fixed (static PDF) product to customers' uploaded files by adding a "static" part to the multipart config.

## Key takeaways
- Part `type` = static product instead of user upload; requires a product ID.
- Gotcha: use the ID of the static PDF config, not the general product ID. General product ID is in the edit-product URL; the static PDF ID is on the product's `static PDF config` page.
- Placement: only at the start or at the end of the combined PDF; not in the middle.
- Optional description. Static product need not be sold or shown on the storefront.
- The generated config shows an extra part in `Parts`, extra entries in `InputItems`, and the item in `Order`.

## Related
- [[the-basic-structure-of-multipart-configuration-xml]]
- [[upload-part-specification-multipart-configuration]]
