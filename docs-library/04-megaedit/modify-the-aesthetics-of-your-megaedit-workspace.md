---
title: "Modify the Aesthetics of your MegaEdit Workspace | ME_030"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1238/modify-the-aesthetics-of-your-megaedit-workspace-me_030"
type: "tutorial"
date: "unknown"
tags: [megaedit, product-options, background-pattern, page-rectangle-color, do-not-print, do-not-select, workspace]
relevance: "high"
---

## Summary
Tutorial on tidying the MegaEdit editor look: a solid static background colour, locked canvas movement, an invisible canvas border, and a purely cosmetic cover shape that hides the white canvas square in the editor without printing. No step-by-step guide exists on the page; this is from the video transcript.

## Key takeaways
- All of these are in the editor `Menu > Product Options` (the "first port of call" for settings); product must be reloaded to see background changes.
- `background pattern` = solid colour, then type the colour value, to get a flat single-colour workspace instead of the checkered background.
- Lock canvas movement (option in Product Options) so the user cannot drag the canvas/label around; it stays fixed on screen.
- `page rectangle color`: enter an RGB value with a fourth value (alpha). Alpha `0` makes the border around the canvas rectangle transparent (removes the black border).
- Trick to hide the white canvas square in the editor but keep white in preview/output: place a clipart field (e.g. a navy circle) over the canvas in the same colour as the background, sized to overspill the canvas edge slightly (same-size leaves a visible outline quirk).
- On that cosmetic field set `do not select` (customers cannot interact) and `do not print` (so preview and output still show the white page, not navy).
- Lives in: MEX/editor template (Product Options + field properties, saved as product default).

## Related
[[setting-default-megaedit-product-settings]] [[megaedit-canvas]] [[megaedit-overview]]
