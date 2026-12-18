---
title: "MegaEdit Canvas | ID:ME_002"
source: "infigo-academy"
url: "https://academy.infigo.net/p/304/megaedit-canvas-idme_002"
type: "tutorial"
date: "2022-11-16"
tags: [megaedit, canvas, dynamic-canvas, canvas-sizes, price-factor, product-landing-page]
relevance: "high"
---

## Summary
Covers creating canvas resources (fixed size, customer-resizable dynamic size, and multi-size with scale factors) and assigning them to a MegaEdit product. Canvases are defined once per storefront and reused across products.

## Key takeaways
- Path: `Catalogue > Product Types > MegaEdit > MegaEdit Canvas`. The same resource links are in a dropdown at the top right of the MegaEdit Products page.
- Canvases are not product specific; assign them per product at `MegaEdit Products > Edit > Canvas` tab, then `Save changes`.
- New canvas fields: canvas name, width/height direct entry, or a preconfigured dimension dropdown (A sizes, portrait and landscape) applied with `Set`.
- If only one canvas is selected on a product the landing page shows no canvas dropdown (just Start). Multiple fixed canvases show as a dropdown on the landing page.
- Dynamic canvas: edit the canvas, `Canvas Properties` tab. Set minimum and maximum for width and height, plus `Width step` / `Height step` (customer can change only by the step or its multiples). Unit choices: Centimeters, Millimeters, Inches, Points; the landing page converts between units.
- Gotcha: all dynamic values must be above 0 or the feature will not activate.
- Checkbox `Same size for all pages`: untick to let each added page have its own size.
- A dynamic canvas must be the only canvas selected on the product. The landing page then shows sliders and direct inputs (price recalculates if size affects it). The size is only a starting point; it can be changed inside the editor.
- Multi-size canvas: edit canvas, `Canvas Sizes` tab, `Add new record`. Each record is a selectable size. Aspect ratio cannot change: each extra size is a scale factor of the default size (set via `Size Factor` edit popup, slider or typed number, e.g. 1.5).
- Each record has factor fields: price factor multiplies the product base price (default 1; 1.5 on a base of 4 gives 6). Other factors (output type price factor, number of pages, base weight) must be left at 1, not 0.
- Multi-size canvas plus other fixed canvases can be selected together on a product; all appear in the landing page list.

## Related
[[product-prep-work]], [[megaedit-output-type]], [[megaedit-stock]], [[creating-a-megaedit-product]]
