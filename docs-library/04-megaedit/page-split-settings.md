---
title: "Page split settings"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1523/page-split-settings"
type: "article"
date: "2022-07-12"
tags: [megaedit, page-split, output, connect-site-flow, product-settings, book-printing]
relevance: "high"
---

## Summary
Page Split rules split a generated output file into meaningful parts (e.g. book cover vs contents) so each goes down its own production route. Rules are defined once in platform settings and assigned to products.

## Key takeaways
- Path to create: `Admin > Settings > Product and Editor Settings > Page Split Settings`. Click `Add new record`, name the rule (meaningful name, it is what you pick on products), click `Insert`. The rule does nothing until splits are added.
- Click the `+` beside the rule to expand, then `Add new record` to create a split. Each split has: name, order (order the splits run against the output file), page range, `Page Type`.
- With Connect Site Flow, the split name becomes the Site Flow component name sent in the request.
- Page range syntax: `1 - 3` (pages 1,2,3); `1,4,10`; `1,4,6 - 9`; `3 -` (page 3 to last); `- 3` (pages 1-3).
- `Page Type` options: `All`, `Odd`, `Even`.
- Example (book): `Name: Cover, Order: 1, Pages: 1, Page Type: All` and `Name: Content, Order: 2, Pages: 2 -, Page Type: All`.
- Assigning: supported product types are Static, MegaEdit, Variable, Multi Part. Only ONE split rule can be assigned per product, via the `Page Split Setup` dropdown on the product (MegaEdit product edit page).
- Page split always runs on the Output file; it does not change output creation itself. Usable by MIS plugins or MegaScripts.
- Lives in: platform settings + product admin (not in the MEX).

## Related
[[megaedit-scripts-config]] [[megaedit-problem-solvers-canvas-layouts-and-output]]
