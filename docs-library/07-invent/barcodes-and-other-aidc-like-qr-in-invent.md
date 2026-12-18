---
title: "Barcodes (and other AIDC, like QR) in Invent | IV_025"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1211/barcodes-and-other-aidc-like-qr-in-invent-iv_025"
type: "tutorial"
date: "2024-04-30"
tags: [invent, barcode, qr-code, aidc, vcard, hri, properties-tab]
relevance: "high"
---

## Summary
Explains how to turn an InDesign frame into a barcode/QR field in Invent, with static or variable-linked content, including QR Advanced modes (Text, Email, Business Card/vCard).

## Key takeaways
- Invent `Properties` tab: field-type dropdown for a frame: `Static` (not variable; unselectable; flattened into the background layer), `Image` (usual image options), `Barcode`.
- Barcode shows a `General` tab (frame behaviour: restrict user interaction, background) and a `Barcode` tab.
- `Type` dropdown selects the barcode/AIDC type. Most types take a single standard value: static text or a variable.
- QR codes add an `Advanced` mode with defined fields: `Text` (phone number and body), `Email` (address, body, subject; opens a pre-populated email), `Business Card` (vCard; scanning pre-populates a new contact with name, email, organisation, etc.).
- Each field can be switched between static text and `Variable` (pick from the Invent variables).
- Gotcha: Invent will not export the MEX while a barcode field is empty; put a single space in any field you do not want populated.
- Extra options: text size/colour, human readable interface (HRI) on/off with its properties, barcode size and padding.
- The barcode is never rendered in InDesign; it is generated in MegaEdit after MEX import and updates live from the linked variables.

## Code / config snippets
None.

## Related
[[megaedit-barcodes]] [[invent-variable-logic]] [[invent-mex-export-troubleshoot]]
