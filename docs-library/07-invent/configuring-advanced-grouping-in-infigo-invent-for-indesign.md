---
title: "Configuring Advanced Grouping in Infigo Invent for InDesign | IV_027"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1258/configuring-advanced-grouping-in-infigo-invent-for-indesign-iv_027"
type: "tutorial"
date: "2024-06-05"
tags: [invent, advanced-grouping, groups, boundary-field, margin, size, auto-self-value-content]
relevance: "high"
---

## Summary
Introduces Invent's Advanced Grouping: align, resize and space grouped fields precisely, including content-based resizing. Covers setup of the group, optional boundary frame, and the per-field margin/size controls.

## Key takeaways
- Based on InDesign groups. Every field in the group must be enabled on the Invent `Properties` tab (image frames: choose `Image` or `Barcode`; text: enable). Then enable the group itself and open its `Advance Options` tab.
- Optional boundary field: an EMPTY image frame included in the group defines the group boundary more exactly than the fields alone. Only empty image frames are offered; once chosen as boundary its other options are hidden and end users cannot select it in MegaEdit.
- Adjustment axis: adjust horizontally, vertically or both; this decides which margins and size parameters (width/height) are controlled.
- Default alignment/spacing presets exist (Align Left/Right/Centre, Space Between, Space Around, Gap) that auto-fill each field's settings; usable as starting points.
- Each field has an `Advanced Settings` section with margin and size controls; field order can be changed with arrow icons.
- Margin/size modes (dropdown per margin/size):
  - `Self` - keep the field's current value from InDesign
  - `Value` - explicit value (overrides current position)
  - `Auto` - computed to fit the group space; weighted
  - `Content` - size from the field's content (text or image)
- Renaming the group in the Layers panel is recommended.

## Code / config snippets
None.

## Related
[[examples-of-advanced-grouping-in-invent]] [[explaining-margin-and-size-specification-options-in-invent-advanced-grouping]] [[group-suppression-in-invent]]
