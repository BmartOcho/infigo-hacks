---
title: "Using MegaEdit Batch Mode to Update Barcodes | ME_029"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1192/using-megaedit-batch-mode-to-update-barcodes-me_029"
type: "tutorial"
date: "2024-03-27"
tags: [megaedit, batch-mode, barcode, csv-plugin, standard-batch-script, server-side-preview]
relevance: "high"
---

## Summary
Step-by-step for populating barcode fields from an uploaded CSV in MegaEdit batch mode (example: price-reduction label with a barcode per product row).

## Key takeaways
- Product `MegaEdit config` > General tab: set `Batch Source` to the `CSV plugin` and tick `Server side preview` (required to preview populated barcodes). Click `Save and Continue Edit`.
- `Scripts` tab: enable both `Barcode Field` and `Standard Batch Script`; save. If either is missing, Infigo support must enable them.
- In the editor: `Add Barcode`, pick the barcode type (it must accept the characters in your data; some barcode types reject letters), double-click > `Details` > `Name`.
- The barcode field `Name` is what maps to a CSV column. Identical field name and CSV column header = automatic mapping; otherwise map manually, or make a field static text.
- Text fields use placeholders (the sample uses a price variable); `Upload CSV` opens the mapping dialog, confirm with `Ok`, then `Preview` to flip through records and see barcode content change.
- Sample CSV had two columns: `Product` and `Price`.
- Lives in: product admin (MegaEdit config + scripts) and MEX/editor (field names).

## Related
[[megaedit-barcodes]] [[megaedit-batch-csv-upload]] [[megaedit-scripts-config]]
