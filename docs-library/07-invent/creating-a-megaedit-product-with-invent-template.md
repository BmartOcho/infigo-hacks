---
title: "Creating a MegaEdit product with Invent template | IV_002"
source: "infigo-academy"
url: "https://academy.infigo.net/p/325/creating-a-megaedit-product-with-invent-template-iv_002"
type: "tutorial"
date: "2022-12-08"
tags: [invent, mex-export, mex-import, megaedit-product, validation, canvas, stock, output-type]
relevance: "high"
---

## Summary
Shows the end-to-end first round trip: export an `.mex` file from the Invent Export tab, convert a stock product to a MegaEdit product in Infigo admin, import the MEX, and launch the editor. Covers what the MEX import auto-creates.

## Key takeaways
- In InDesign: Invent panel > `Export` tab > `Set Export File` (name and location) > `Start Validations` > fix any messages > `Export`.
- Validation checks the Invent configuration before export; problems make the export fail with warnings. The most common warning is that the document must be saved first.
- On export you must confirm you hold the licence for all media and fonts in the exported content.
- Infigo admin path to convert: `Catalogue > Product Types > MegaEdit > MegaEdit Products > Add New`; select the stock product to convert, optionally choose the MEX file at that point (can be supplied later), then `Create a new MegaEdit product`.
- `MEX import` button (on the MegaEdit product details) shows what was imported.
- The MEX import automatically creates the mandatory resources: a Canvas, a Stock item and an Output Type (from the InDesign spec), and links fonts, clipart and other data to the product. A manual MegaEdit product needs these created by hand.
- The imported template is still editable inside MegaEdit afterwards.
- Launch from the storefront product page; the exported Invent template is available in the editor.

## Related
[[invent-export-package]] [[mex-file-format-anatomy]] [[invent-mex-export-troubleshoot]] [[megaedit-crash-course]]
