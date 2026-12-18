---
title: "MegaEdit Problem Solvers: Canvas, Layouts & Output"
source: "infigo-academy"
url: "https://academy.infigo.net/p/3870/-megaedit-problem-solvers-canvas-layouts-output-"
type: "article"
date: "unknown"
tags: [megaedit, canvas, output-type, layouts, dynamic-canvas, spine-width, page-rotation, megascript]
relevance: "high"
---

## Summary
Compendium of canvas, layout and output how-tos: per-product positional checks, dynamic canvas behaviour and sizing, margins and zoom padding, spine width, output type settings, output page rotation, and canvas size choice on the landing page.

## Key takeaways
- `Do not check for positional issues`: editor `Menu > Product Options > General Field Features`; per product, stops out-of-canvas positional error messages (test by impersonating a registered user).
- Dynamic canvas: uploaded images/PDFs are always scaled to fill the full canvas in preview; there is no setting to show the original size.
- Text field `Margin` value (text options pop-up `Details` tab) adds pixel padding around all sides so some fonts can bleed outside the field.
- `Zoom Padding` (editor `Product Options`, also settable in admin `MegaEdit Product Settings` defaults): pixel padding between canvas edge and work area when `Reset Zoom` is clicked.
- Spine calculator constants (from the page's table): `Minimum spine width` 6.5, `Additional spine` 1.524, `Page Micron thickness` 101.6; e.g. 100 pages: spine (pages only) 5.08 / total 6.604; 10 pages total 2.032 but end spine width floors at 6.5.
- Rename a page number label: editor `Show Menu > Edit Page Data` > `Page Name` field (blank shows the number).
- Imperial/metric: admin `Configuration > Measures > Measure Dimensions` > `Mark as primary dimension` > `Select`.
- Edit/delete layouts: `Catalogue > Product Types > MegaEdit Products > MegaEdit Canvas` > Edit canvas > `Layout Categories` tab > `Configure`; layout .json files: gear icon renames, X deletes. Renaming/deleting here changes it in MegaEdit.
- Output page rotation via MegaScript `Page Rotation`: `Configuration > MegaScripts > MegaScripts Instances` > create instance (enable `Enabled` and `Output Creation`), config keys: `pageConfig` (`"all"`, `"odd"`, `"even"`, `"1"`, `"3-5"`), `rotation: { angle }` (0, 90, 180, 270), `attributeName`, `attributeValue` (rotate only when the attribute has that value). Assign via the product's `Output MegaScript` dropdown (MegaEdit, Infigo Product, Multipart).
- Canvas size via product attribute (standard MegaEdit only, NOT Invent templates): make each canvas, assign all, create an attribute whose values EXACTLY match the canvas names; use Form Builder script config `{ hideForm: true, hideTabArea: false, SizeControlAttribute: "<attribute name>" }`; disable global `Show Canvas Options on Product Landing Page` (`MegaEdit Products Settings > Product Attributes` tab) to avoid duplicate selectors; optionally enable `Hide global options dialog` in `Product Options` to stop customers changing size.
- Coil binding: create a clipart category (e.g. `Coil Bindings`), upload the image, assign to product, drop onto canvas; on the clipart `Details` tab enable `Do Not Print` and `Show In Preview Despite Not Being Printed`; `Save Product as Default`.
- Output Type (`Catfish > Infigo Variable Data > Dynamic products > Output Type`): `Name`, `Description`, `Bleed`, `Unit` (Inches, Pts, Cm, Mm). Covers: `Use Covers`, `Cover differences`, `Cover Wrap`, `Edit cover inside pages`, `Separate cover pages front and back` (+ swap option), `Gutter`, `Upload a gutter image`. Margins are non-printing guides (green default, colour in product options). Price and weight factors are percentage multipliers (1.5 = +50%). Spine: `Additional width the cover adds to the spine`, `Minimal spine width`, `Duplex Printing` (halves page count in spine calc), `Spine Tiers` (stepped widths by page count).
- Layout selection on load: `Dynamic Form Builder` script config keys `useLayoutQuickSelect`, `startOnLoadLayoutQuickSelect`, `layoutCategoryFilter`, `layoutSelectTitle`, `layoutMapping` [ {name, pages:[{nr, layout}], thumbnailUrl} ], plus `textAreaTag`, `textFieldTag`, `customAreaTag`, `customFieldTag`, `paddingFactor`, `zoomEnabled`; popup is unstyled, thumbnails are uploaded via CSS Override.
- User-controlled canvas dimensions: canvas `Dynamic Size` fields (min/max width and height plus step) all > 0 enables it (0 disables); `Same Size for all pages` must be disabled; enable `Show Canvas Options on Product Landing Page`; only ONE canvas assigned to the product; units supported include mm, cm, m, pt, in, ft; in editor click canvas dimensions (top right) with `Change only current page` checkbox.
- Canvas sizes as dropdown: assign multiple canvases, enable `Show Canvas Options on Product Landing Page`; the label comes from the canvas `Canvas Sizes` tab name (default "Default"; cannot be blank).

## Code / config snippets
```
{
  pageConfig: "all", //"odd","even","1","3-5"
  rotation: { angle: 90 }, //0, 90, 180, 270
  attributeName: 'Orientation',
  attributeValue: 'Portrait'
}
```
```
{ hideForm: true, hideTabArea: false, SizeControlAttribute: "Size" }
```

## Related
[[megaedit-problem-solvers-getting-started-and-editor-how-tos]] [[megaedit-problem-solvers-megascripts-form-builder-and-data]] [[megaedit-problem-solvers-editor-appearance-product-page-and-pricing]] [[megaedit-canvas]] [[stock-creation-and-settings-megaedit]] [[page-split-settings]]
