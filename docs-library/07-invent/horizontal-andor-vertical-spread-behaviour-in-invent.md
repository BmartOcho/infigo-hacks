---
title: "Horizontal and/or Vertical Spread Behaviour in Invent | IV_Logic_004"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1272/horizontal-andor-vertical-spread-behaviour-in-invent-iv_logic_004"
type: "tutorial"
date: "unknown"
tags: [invent, spread-behaviour, spread-vertically, spread-horizontally, field-order, group, z-shape]
relevance: "high"
---

## Summary
Explains the three spread settings (vertical, horizontal, vertical and horizontal) and how field order within the group sets the movement priority.

## Key takeaways
- Spread behaviour drop-down options: `Spread vertically`, `Spread horizontally`, and horizontal and vertical (combined).
- Vertical or horizontal only: set **no group master**, then pick the direction. Remaining fields move only in that direction when one is hidden.
  - Vertical example: hide field 1, field 2 moves up.
  - Horizontal example: hide field 1, field 2 moves left.
- **Field order matters**: the order of the fields in the group's list (reorderable in InDesign) sets priority.
  - With 1 above 2, hiding 1 makes 2 move into the gap; hiding 2 does NOT move 1 (1 has priority).
  - Putting 2 above 1 reverses it.
- Combined horizontal and vertical spread moves fields in a **Z shape** (2x2 example: hide 1, then 2 moves left, 3 moves up, 4 moves left; hide 3, then 4 moves up).
- Reversing the order (4,3,2,1) makes everything move towards field 4 instead of field 1.
- Template-side Invent group setting.
- Step-by-step guide unavailable; content from transcript.

## Related
[[configuring-spread-behaviour-in-invent]], [[group-master-behaviour-in-invent]], [[what-is-spread-behaviour-in-invent]]
