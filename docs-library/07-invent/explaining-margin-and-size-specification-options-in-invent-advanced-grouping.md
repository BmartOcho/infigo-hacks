---
title: "Explaining Margin and Size Specification Options in Invent Advanced Grouping | IV_028"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1260/explaining-margin-and-size-specification-options-in-invent-advanced-grouping-iv_028"
type: "tutorial"
date: "unknown"
tags: [invent, advanced-grouping, margin, self, value, auto, weighting]
relevance: "high"
---

## Summary
Explainer for how `Self`, `Value` and `Auto` margin options combine between adjacent fields in an Advanced Group, including how Auto weightings share leftover space.

## Key takeaways
- The total gap between two adjacent fields is shown in a diagram at the bottom of the dialog; that total is what is used in MegaEdit.
- `Self`: keeps the InDesign spacing. Both margins show the total gap (e.g. 10 mm) but the gap is NOT doubled; it stays 10 mm and is maintained when fields move. Values not editable.
- `Value`: the two adjoining margin values are ADDED. 10 + 10 gives a 20 mm gap; 0 + 10 gives 10 mm.
- `Auto`: distributes the space left in the whole boundary (after fixed/Self margins and field sizes). The weighting sets each margin's proportion: equal weights of 1 split 10 mm as 5/5; weights 2 and 1 give the weight-2 margin the larger share.
- Boundary-facing margins touch only one margin, interior gaps involve two, so for equal gaps use weighting 2 on exterior margins and 1 on interior margins (example: 30 mm free space gives 10 mm in each of three gaps).
- Auto is often combined with Self/Value on other margins.
- A downloadable basic guide is linked on the page.

## Code / config snippets
None.

## Related
[[configuring-advanced-grouping-in-infigo-invent-for-indesign]] [[examples-of-advanced-grouping-in-invent]]
