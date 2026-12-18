---
title: "Considering Minimum and Maximum Order Limits on Multipart Versioned Products"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2415/considering-minimum-and-maximum-order-limits-on-multipart-versioned-products"
type: "article"
date: "unknown"
tags: [multipart, versioned-products, basket-settings, min-max-quantity]
relevance: "medium"
---

## Summary
A basket setting that makes min/max quantity checks apply per version of a multipart versioned product, instead of on the combined total.

## Key takeaways
- Setting: `Consider versions on minimum / maximum basket quantity checks`
- Path: `Configuration > Settings > Basket Settings`
- On: each version is validated against product Min/Max (e.g. 2,500 per design). Off: combined quantity of all versions is used (legacy behaviour).
- Enable and `Save`; at checkout orders are rejected if any single version falls below or above the limit even if the total is fine.
- Platform setting (storefront-wide).
- Companion setting `Allow quantity editing for versions` is in [[multipart-problem-solvers]].

## Related
- [[how-to-customise-helper-text-on-multipart-versioned-product-ui]]
- [[multipart-problem-solvers]]
