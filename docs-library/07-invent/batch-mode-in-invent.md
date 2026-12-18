---
title: "Batch mode in Invent | IV_021"
source: "infigo-academy"
url: "https://academy.infigo.net/p/842/batch-mode-in-invent-iv_021"
type: "tutorial"
date: "2023-10-12"
tags: [invent, batch-mode, csv-upload, excel-upload, field-mapping, image-upload, megaedit]
relevance: "high"
---

## Summary
Covers enabling Batch mode in Invent so MegaEdit users can populate a template from CSV or Excel (e.g. many business cards), including the Setup > Mode settings, variable and layer requirements, image handling, and the MegaEdit-side import/preview flow.

## Key takeaways
- Invent `Setup` tab > `Mode` sub-tab > `Operation Mode`: `Single` (default) or `Batch`. Batch reveals:
  - `Batch Sources` - CSV, Excel or both
  - `Mapping` - show a field-mapping screen on upload. If disabled, variable names, field names and CSV column headers must match exactly
  - `Records` - minimum and maximum allowed records in the file
  - `Validation Enabled` - records validated on upload (up to a maximum of 1000); invalid records are rejected
  - `Sample Download` - adds a button in the MegaEdit editor to download a sample CSV/Excel with correct headers and a sample row
  - `Upload Button` - highly recommended on; the alternative (handling upload via scripts) is not recommended
- Variables: tick `Controlled by batch source` on each variable fed by the file; it is then hidden from the MegaEdit form.
- InDesign layer names for text/image fields must be identical to the Invent variable names (rename in Layers panel); link fields to variables on the Invent `Properties` tab (`Mapped`).
- Images: `Setup` > `Image` > `Show Image Upload Area` = `Automatically` (vs `false`) creates an Images tab in the editor; can alternatively be enabled later in MegaEdit. Users upload images to albums; the batch file references images by full filename with extension.
- Image reference format in the data file: default gallery `image.png`; alternate gallery `gallery/image.png`.
- MegaEdit side: `Import Spreadsheet` > placeholder mapping screen (matching names auto-paired; only shown if Mapping enabled) > `OK` > message box reports result (e.g. records mapped). Imported data is not shown in the main viewer; use `Preview` then `Next Record` to step through.
- The batch capability was long available in MegaEdit; this moves its configuration into Invent.

## Code / config snippets
None.

## Related
[[megaedit-batch-csv-upload]] [[invent-setup-tab]] [[renaming-frames-in-invent]]
