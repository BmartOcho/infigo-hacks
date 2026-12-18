---
title: "Configuring image fields in MegaEdit | ID:ME_008"
source: "infigo-academy"
url: "https://academy.infigo.net/p/311/configuring-image-fields-in-megaedit-idme_008"
type: "tutorial"
date: "2022-11-22"
tags: [megaedit, image-field, image-frame, details-tab, emulate-user-mode, product-default, movement-restriction]
relevance: "high"
---

## Summary
Explains the image field (image frame) in the MegaEdit editor: placing, transforming, the option tabs, resolution/position warnings, and the Details tab that decides what customers may change. Also shows Emulate User Mode and Save as product default. (Page title reads "Configuring image frames in MegaEdit".)

## Key takeaways
- Add a frame by dragging from the `Add Image` button onto the canvas. Resize by dragging the black boxes, rotate with the offset square above top centre, reposition by dragging inside.
- Drag an image from the `Images` gallery onto a frame; image rescales to fill the frame (frame size does not change). Dropping another image replaces it.
- Warnings (yellow icon, details via `More info`): resolution issues (image too small for quality output) and positional issues (frame outside canvas).
- Double-click a frame to open Image Options with tabs: `Image Options` (rescale, rotate, flip, reorder forward/back, reset frame, remove image, delete, duplicate), `Effect Options` (effects such as black and white / sepia, opacity, brightness, contrast, tint, sharpness, blur), `Border and Background Options` (border style, colour, corner radius, background colour with opacity), `Shadow Options` (enable, position, blur, transparency, colour), and `Details`.
- `Details` tab is the key admin tab: it enables/disables each customer option. It has a movement restriction section (default `free`; fixed, horizontal or vertical only), a limit on customer resizing, `Do not open pop up` (no Image Options popup), `Do Not Delete`, `Do Not Select` (customer cannot select; only action is replacing the image), `Fit without cropping` (shows entire image inside frame), and `Help text`.
- `Menu > Emulate User Mode` (on/off) previews the customer experience; toggle again to return to admin mode.
- `Menu > Admin settings > Save as product default` saves the layout as what loads for the product. Images placed in frames are removed on save; the customer supplies them by upload or gallery.
- This is template (editor) configuration saved into the product's default layout.

## Related
[[configuring-text-fields-in-megaedit]], [[placeholders-in-megaedit]], [[masks-in-megaedit]], [[clipart-in-megaedit]]
