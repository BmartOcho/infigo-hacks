---
title: "An Overview of the \"MultiPart Config\" page"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2217/an-overview-of-the-multipart-config-page"
type: "tutorial"
date: "unknown"
tags: [multipart, multipart-config, pitstop-profile, page-split, output-megascripts, price-per-page]
relevance: "high"
---

## Summary
Tour of the product-level `Multi-part config` page: price per page, output PDF profile, page split, output MegaScripts and the main XML configuration window. Aimed at admins setting up multipart upload products.

## Key takeaways
- Where: Product Management > Edit product > top-right button `Multi-part config`. Settings apply only to that product.
- `Price per page` - one static value; price scales with the number of pages the customer uploads.
- `Output PDF profile` - a PitStop profile run on the generated output PDF after merging (example: a grayscale profile that strips colour). Applied after the output is created.
- Page split - the reverse of merge: split one PDF into several.
- `Output megascripts` - attach MegaScripts to the product (see [[megaedit-scripts-config]]).
- Configuration window - manually written XML defining upload areas, allowed page counts, etc. (detailed in [[the-basic-structure-of-multipart-configuration-xml]]).
- Product-level (not MEX) configuration.

## Related
- [[what-are-multipart-products-with-examples]]
- [[upload-part-specification-multipart-configuration]]
- [[multipart-problem-solvers]]
