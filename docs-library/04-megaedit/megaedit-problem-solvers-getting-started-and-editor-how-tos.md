---
title: "MegaEdit Problem Solvers: Getting Started & Editor How-Tos"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2687"
type: "article"
date: "unknown"
tags: [megaedit, fonts, clipart, backgrounds, layouts, text-style-options, bullet-point-list, faq]
relevance: "high"
---

## Summary
Compendium page of many short how-tos: editor basics, adding pages/images/text/clipart, fonts, canvas/background/layout/clipart/placeholder categories, text styles, layout-restricted backgrounds and a short FAQ.

## Key takeaways
- Text alignment: only `left`, `center`, `right`; `justify` is not supported (by design, all products incl. Invent and Form Builder).
- Retain layout on new page: editor `Show Menu > Edit Page Data` > `New Page Defaults` > `Layout`; value format `LayoutCategoryName|LayoutName` (pipe, no spaces around it, case and space sensitive, e.g. `Default Layouts|4 image layout`). Then `Save`, `Save as product default`, refresh.
- Text on curve: product `MegaEdit > scripts`, tick the text on curve field script (raise a ticket if absent); then product `fields > add text on curve`; curve values come from `<storefront URL>/toch.html`. `Show render mode` is not supported on the custom fields this uses, so styling is limited.
- Bullet point list script: product `Scripts` tab, tick `Bullet Point List`. Config keys: `mode` (`image` or `text`), `image {clipartAlbum, clipartName}`, `position {x, y, width, height}`, `text {font, fontSize, color, character}`. Tag the text field `bulletpointlist`; a bullet is inserted at each line break.
- Clipart: create a Clipart Category first (admin `Catfish > Infigo Variable Data > Dynamic Products > General Data > Clipart Categories` tab, `Add new record`, optional `Show only for admins`, `Configure` to upload; only JPG, PNG, PDF), then enable it on the product (`Edit > Clipart Categories`). Clipart does not affect image variables.
- Pages: product `Product Properties` tab `Minimum number of pages` / `Maximum number of pages`; minimum is at least 1, default minimum is 2; if Booklayout enabled the minimum is 2. New page is added right of the selected page.
- Adding fonts: generate a "Font Kit" (Font Squirrel Expert setting with WOFF, WOFF2, EOT, TTF, SVG; or Transfonter TTF/EOT/WOFF/WOFF2), upload one font at a time. Admin `Catalogue > Product Types > MegaEdit > MegaEdit General Data > Font Categories` tab: `Add new record`, optional `Show only for admins`, `Insert`, `Configure`, upload font folder, `Generate Font Data`, `Clear Cache`, then on the product `Fonts` tab pick the category and `Save Changes`. Do not rename fonts (causes errors where used); re-upload under a new name instead.
- Canvas: `Catalogue > Product Types > MegaEdit > MegaEdit Canvas > Add New`; fields `Name`, preconfigured dimension (optional), `Unit`, `Width`, `Height`. Background Categories, Layout Categories tabs only appear after a canvas exists. Background colours: name does not need to match the colour value. Layout Categories `Configure` lets you add themes and upload layout JSON files.
- Placeholder images: `General Data > Placeholder Categories` tab; assign via product `Edit > Placeholder Categories`; `Add Image` then uses a placeholder automatically.
- Text style options (editor `Menu > Style Options`): Style Items (Font Family, Bold, Italic, Underline, Strike, Font Color, Font Size, Alignment, Opacity, Leading, Word Spacing, Character Spacing, Paragraph Spacing) grouped into Style Groups; assign via text field last tab setting `Assign Style Group`. One group per text field; an item can be in many groups. Save as product default.
- Layout-restricted backgrounds: enable `Layout Restrictions` (editor `Show Menu > Product Options`, Left Pane section); when saving a layout pick the background category that applies only to that layout.
- Circular image: image field `Border and Background Options` (line type Solid/Outline/Outer), border `Width` far left, `Radius` far right, height = width, and disable `Fit without cropping` in the `Details` tab.
- Unable to remove image from album: images on the canvas are "in use"; jobs auto-save for 30 days so closed jobs still hold images. Album Management tab is shown via `Configuration > Settings > Customers settings`, setting `Hide 'Albums' tab`. Workaround: save the product URL and reopen it to delete the image.
- Copy/paste/cut shortcuts failing: two settings under `Menu > Product Options > Basic Features` must be unticked (their names are not given in the text).
- Pop-up message in editor: Admin Editable Content, custom tab, new content block, assign it in the MegaEdit product instructions. Do not copy Invent-built MEX products; rebuild from scratch.
- `Restrict Printing for HighRes watermark`: `Configuration > Settings > Product and Editor Settings > Infigo Settings`; untick to let users print downloaded previews.
- Hiding left-hand menu for customers: set the background category used to admin-only on the canvas; admins always see all left tabs.

## Related
[[megaedit-problem-solvers-canvas-layouts-and-output]] [[megaedit-problem-solvers-megascripts-form-builder-and-data]] [[megaedit-problem-solvers-editor-appearance-product-page-and-pricing]] [[megaedit-canvas]] [[creating-a-megaedit-product]]
