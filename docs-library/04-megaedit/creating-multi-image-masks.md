---
title: "Creating multi-image masks | ID:ME_015"
source: "infigo-academy"
url: "https://academy.infigo.net/p/317/creating-multi-image-masks-idme_015"
type: "tutorial"
date: "2022-11-28"
tags: [megaedit, masks, clipart, image-field, z-order, do-not-select]
relevance: "medium"
---

## Summary
Shows how to mask several image fields at once using a single clipart image with transparent cut-outs layered on top of the fields. Distinct from Mask Categories (ME_013), which apply one mask per image field.

## Key takeaways
- Prerequisites: a clipart category applied to the product; a clipart image with transparent space where the customer image fields should show; test images in the editor.
- Method: create image fields and position roughly; open `Cliparts` tab and drag the clipart frame onto the canvas; resize and position.
- Z-order: double-click a frame, use the `Arrange` section in Image Options to move forward/back. Final order must have the clipart on top, covering the image fields.
- Set `Do Not Select` on the clipart (Details tab) so customers cannot grab the overlay instead of the field beneath.
- Verify with `Menu > Emulate User Mode`, then drag images from `Images` into the fields.
- Uses clipart (not the Mask Categories feature); it is an overlay technique saved in the template.

## Related
[[masks-in-megaedit]], [[clipart-in-megaedit]], [[configuring-image-fields-in-megaedit]]
