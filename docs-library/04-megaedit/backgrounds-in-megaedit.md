---
title: "Backgrounds in MegaEdit | ID:ME_020"
source: "infigo-academy"
url: "https://academy.infigo.net/p/320/backgrounds-in-megaedit-idme_020"
type: "tutorial"
date: "2023-01-09"
tags: [megaedit, backgrounds, background-categories, canvas, background-colour, product-default]
relevance: "high"
---

## Summary
How to offer selectable backgrounds (images and solid colours) to MegaEdit products through Background Categories. They are defined on a canvas specification, so they appear wherever that canvas is used.

## Key takeaways
- Location: MegaEdit canvas record (`Catalogue > Product Types > MegaEdit > MegaEdit Canvas > Edit`), `Background Categories` tab, `Add new record` (name, description, admin-only option), `Insert`, `Configure`. Backgrounds are NOT a separate resource set; they belong to the canvas.
- Upload images (multi-upload allowed, progress shown, thumbnails listed). Image name link re-downloads; settings icon renames or deletes each.
- Gotcha: a background image always stretches to fill the canvas area, so image dimensions/aspect ratio must match the canvas (A4 canvas with A4 image) or it distorts.
- `Add Background Color`: name plus HEX input or colour picker (RGB, HSL, HEX). Multiple colours can be defined.
- Because it is stored on the canvas, every product using that canvas gets the category.
- In the editor a `Background` tab appears at left: pick a category, drag a thumbnail onto a page; drag another on top to replace. `Menu > Save as product default` keeps it as the loaded default.

## Related
[[layouts-in-megaedit]], [[megaedit-canvas]], [[megaedit-problem-solvers-canvas-layouts-and-output]]
