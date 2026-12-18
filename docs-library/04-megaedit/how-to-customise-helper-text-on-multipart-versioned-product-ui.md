---
title: "How To Customise Helper Text On Multipart Versioned Product UI"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2421/how-to-customise-helper-text-on-multipart-versioned-product-ui"
type: "article"
date: "unknown"
tags: [multipart, versioned-products, version-help-text, language-strings, product-variant, product-group]
relevance: "medium"
---

## Summary
Version Help Text adds a localized tooltip to the version-selection screen of versioned multipart products, plus two translatable labels (Name, Quantity).

## Key takeaways
- `Enable Versioning` (Product Variant and Product Group editors, `Versioning` section; Product Management > Edit > Info tab) must be on first.
- `Version Help Text` appears directly under it. Editors: Rich Text, CodeMirror, Content-Template. Language-specific tabs; falls back to the Standard tab if a translation is missing; tooltip hidden if both empty.
- Group-level versioning pushes the same help text to every multipart product in the group.
- Language strings for the new labels: `vue.web.versioning.name.label` (Name, above custom name input) and `vue.web.versioning.quentity.label` (Quantity, above selector). The second key is spelled "quentity" in the source.
- Verify on storefront: open product, expand version-selection box, confirm tooltip.

## Related
- [[considering-minimum-and-maximum-order-limits-on-multipart-versioned-products]]
- [[multipart-problem-solvers]]
