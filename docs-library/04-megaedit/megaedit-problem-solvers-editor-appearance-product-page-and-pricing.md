---
title: "MegaEdit Problem Solvers: Editor Appearance, Product Page & Pricing"
source: "infigo-academy"
url: "https://academy.infigo.net/p/3872/-megaedit-problem-solvers-editor-appearance-product-page-pricing-"
type: "article"
date: "unknown"
tags: [megaedit, upload-ui, watermark, product-attributes, pricing-script, spell-check, css-override, product-options]
relevance: "high"
---

## Summary
Compendium of editor-appearance, product-page and pricing how-tos: Upload UI, watermarked previews, shipping weight, menu hyperlinks, CSS-based background/price/menu hiding, add-to-basket in preview, product attributes on the landing page, canvas-area pricing, spell check, and several small setting fixes.

## Key takeaways
- Upload UI: product `MegaEdit Config` > `Upload UI` section > tick `Use Upload UI` (ask support if missing). Native PDF, PNG, JPG, TIFF. `Convert Image to PDF on Upload` only needed with the Enfocus preflight module. Multi-page PDFs require `MediaSupportMultiplePages` (admin Media Album Settings). Canvas must be a dynamic canvas; it grows/shrinks to the artwork within min/max. Product Properties: `Allow full editor in Upload UI`; buttons `Edit in full editor`, `Show Preview`.
- Watermarked PDF preview (admin only, editor `Menu > Product Options > Additional Download Support`): `PDF Download`, `Watermark Text`, `Restrict printing`, `Max page count` (-1 = all pages).
- Shipping by weight: `Catalogue > Product Types > MegaEdit > MegaEdit Output types` > edit > bottom `Weight` (0 removes extra weight).
- Menu hyperlinks: Admin `Content Management > Editable Content > MegaEdit Show Menu`.
- Editor background image: upload in `Content Management > CSS Override`, set Canvas settings in `MegaEdit product settings > Default Product Configuration` tab, add CSS `.DynamicProductWrapper .canvas-container { background-image: url('{images}/background.jpg'); background-size: cover; background-position: center; }`; clear cache; global to all MegaEdit products.
- Instructions panel: Editable Content block `Infigo Editor Instruction Panel` (or a custom block) assigned in product MegaEdit Config `instructions` tab. Loading screen hint is the sitewide Editable Content entry `MegaEdit.LoadingScreen.Hints` - clear its body (and title) to remove it; the product checkbox does not control it.
- Add to Basket: global `MegaEdit Product Settings > Default Product Configuration > Allow Add to basket`; per product `Menu > Product Options > Allow Add to basket`; script `Editor.UI.ShowEditorUi('addtobasket', true)`; in previews set `Product Properties > Preview Config` `{ showAddToBasketButton: true }`.
- Hide barcode button: Barcode Fields script config `{ ShowButton: false }` (not in standard Product Options). Hiding the left Fields tab moves Add Text/Add Image to the top menu.
- `Emulate user mode` shows field-level behaviour only (e.g. hidden Border/Shadow tabs); left pane tabs still show for admins; use admin `Customer Management > impersonate user` for the full customer view.
- Attributes on landing page: `Configuration > Settings > Product and Editor settings > MegaEdit Product Settings > Product Attributes` tab: `Show Canvas Options on Product Landing Page`. Per attribute selection mode: `DropdownList`, `RadioList`, `SmartSelection` (threshold number). Attributes: Canvas, Canvas Size, Output Type (all assigned output types must have covers enabled or none), Stock (shown only with 2+ options), Page Count (excludes covers), Spine Width (mm), Weight (g/m^2), Width/Height (dynamic canvas; mm, cm, m, pt, in, ft), Number of Records (batch). Default system names use prefix `CATFISH_ME_` (e.g. `CATFISH_ME_CANVAS`, `CATFISH_ME_STOCK`, `CATFISH_ME_OUTPUTTYPE`, `CATFISH_ME_WIDTH`, `CATFISH_ME_HEIGHT`, `Catfish_ME_NumRecords`). Renaming creates a NEW attribute; do not edit these unless support advises.
- Canvas-area pricing: pricing script reads `Item.Attributes` keys `Catfish_ME_Width` and `Catfish_ME_Height` (values such as "452 mm"; parse with parseFloat), convert mm to m and multiply by price per m2. Works for fixed, dynamic and Upload UI canvases. Apply the script under the product variant's `Pricing Script` section.
- Price overlaps canvas: CSS Override rule hiding `.editorBottom .priceContainer { display: none; }` (per storefront). Hide menu in iFrame: `.megaEditBodyClass-RegisteredUser .catfish-classes .me-global-menu { display: none; }`.
- Show in preview but not print: editor field details tab `Show in Preview despite not being printed`; Invent panel `Properties > General > Show in preview when not printing` (Invent plugin 2.8.7+ needed for export).
- Quantity tier prices showing 0: with `Use quantity based pricing` on, enable `Ignore MegaEdit pricing for this product` in the product's MegaEdit config, clear cache.
- Duplicate jobs from double-clicking Start: `Configuration > Settings > Product and Editor Settings > MegaEdit Products Settings > Settings tab > General Settings > Start Design loading animation` (ticked by default).
- Spell check (British English): `MegaEdit Products Settings > Default Product Configuration`: `Check spelling` (default False) and `Restrict basket on spelling issues` (default False, Warnings Handling section); per product `Menu > Product Options` (`Check Spelling` in Basic Features, `Restrict basket On Spelling Issues` in Warning Handling); per text field `Exempt Spell Check` on the Details tab. Capitalised words, words with numbers and right-to-left text are not checked.

## Related
[[megaedit-problem-solvers-getting-started-and-editor-how-tos]] [[megaedit-problem-solvers-canvas-layouts-and-output]] [[megaedit-pricing-script-item-properties]] [[setting-default-megaedit-product-settings]]
