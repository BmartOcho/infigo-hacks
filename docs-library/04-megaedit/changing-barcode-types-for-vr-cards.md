---
title: "Changing Barcode Types for VR Cards"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2400/changing-barcode-types-for-vr-cards"
type: "article"
date: "unknown"
tags: [megaedit, invent, barcode, qr-code, code-39, mex-import, vr-cards]
relevance: "medium"
---

## Summary
Limitation article: a QR code field created in Invent cannot be switched to another barcode type (e.g. Code 39) in MegaEdit after the MEX import. Create a new barcode field in MegaEdit instead. (Academy category: Invent > Invent Logic.)

## Key takeaways
- In Invent, choosing QR code for a barcode field unlocks extra input options suited to VR cards; a simpler type such as `Code 39` gives only a basic single text input.
- After MEX import, the Invent-made QR code displays correctly.
- Changing an imported QR field to another type (e.g. QR to Code 39) in MegaEdit gives an unpopulated field or only the basic Invent text. It does not work as expected.
- Workaround: add a brand-new barcode field directly in MegaEdit when a different type is needed; creating a QR from scratch in MegaEdit is fine.
- Lives in: Invent template (type chosen at design time) / MEX; MegaEdit barcode field.

## Related
[[megaedit-barcodes]] [[invent-mex-export-troubleshoot]] [[mex-file-format-anatomy]]
