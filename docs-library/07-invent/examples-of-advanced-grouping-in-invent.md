---
title: "Examples of Advanced Grouping in Invent | IV_029"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1259/examples-of-advanced-grouping-in-invent-iv_029"
type: "tutorial"
date: "2024-06-05"
tags: [invent, advanced-grouping, alignment, space-between, space-around, gap, auto-weighting]
relevance: "high"
---

## Summary
Walks through the default alignment/spacing presets for Advanced Groups and exactly which margin modes and weightings each one applies, with the resulting MegaEdit behaviour. Example group: 2 text fields, 1 image field, and an empty image frame as boundary.

## Key takeaways
- Presets: `Align Left`, `Align Right`, `Align Centre`, `Space Between`, `Space Around`, `Gap`. Open `Advanced Settings` per field to see what was applied; all values remain editable.
- Align Left: first field left margin `Value` 0; middle fields `Self`; last field right margin `Auto`, others `Self`.
- Align Right: `Self` everywhere except extreme margins: left `Auto`, right `Value` 0.
- Align Centre: extreme left and right margins both `Auto` with weighting 1 (equal share of free space); rest `Self`.
- Space Between: extreme margins `Value` 0; every interior margin `Auto` weighting 1 (equal gaps, outer fields flush to boundary).
- Space Around: all margins `Auto`; interior margins weighting 1, the two extreme margins weighting 2 (because an interior gap is made of two margins).
- Gap: enter one fixed gap value (unit adjustable); applied as `Value` to margins touching another field, 0 on the boundary-facing margins.
- Field order in the list matters; reorder with arrows if auto-detection is wrong.
- Field boundaries are not shown in the final product (the video uses a debug mode to display them).

## Code / config snippets
None.

## Related
[[configuring-advanced-grouping-in-infigo-invent-for-indesign]] [[explaining-margin-and-size-specification-options-in-invent-advanced-grouping]]
