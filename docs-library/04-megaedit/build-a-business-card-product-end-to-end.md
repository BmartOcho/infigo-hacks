---
title: "Build a Business Card Product, End to End"
source: "infigo-academy"
url: "https://academy.infigo.net/p/3918/build-a-business-card-product-end-to-end"
type: "tutorial"
date: "2026-10-19"
tags: [invent, megaedit, mex-import, text-variable, image-variable, clipart-set, setup-forms, business-card]
relevance: "high"
---

## Summary
16-step walkthrough from an InDesign design to a live MegaEdit business card product via Invent and a `.mex` export. Includes a downloadable sample pack. Good baseline for what Invent settings map to in MegaEdit.

## Key takeaways
- Card: 85 x 55 mm, 3 mm bleed; layers `Background` (locked artwork) and `Editable`. Use a fixed line height; `Start Validations` flags automatic line height.
- Invent panel has five tabs: `Resources`, `Variables`, `Properties`, `Setup`, `Export`.
- Resources: `Add Resource Set` > `Clipart Set` > `Add Images / PDF` > Save. Needed to offer clipart in an Image Variable.
- Text field: Properties > `Enable` > `Link to new variable` > `Text Variable`. Frame text becomes default. Variable options: name, `Mode` (`Single Line`), `Prepopulate Data` (e.g. `Full Name`, `Mobile` prefill), `UI Info` Label and Help text, validation preset `Email`. Prefill works only for signed-in registered customers.
- Image Variable: Variables > `Add Variable` > `Image Variable`; `Allow Image Upload`, plus tick clipart resource sets. Map frame: Properties frame Type `Image`, `Mapped` Type `Variable`.
- Lock layout: each frame Properties > General > Restrictions, untick `Allow Rotation`, `Allow Movement`, `Allow Resizing`, `Allow Z-order Adjustments`, `Allow Deletion`.
- `Setup Forms` sets field order. Setup > Field: untick `Allow adding text fields` and `Allow adding image fields`; Setup > Mode `Single`.
- Export: `Set Export File` (not a OneDrive-synced folder), `Start Validations`, `Export`, confirm Media and Font License Confirmation.
- Product: Catalogue > Products > Product Management > `Add new`, Product type `MegaEdit`, `Upload Invent Package` (.mex), `Create`. Then description, price on `Product variants`, `Category mappings`, `Pictures`.
- Re-import after change: Catalogue > Product Types > MegaEdit > MegaEdit Products > `Mex Import`; keep `Update product image` unticked to preserve pictures.
- Sample pack zip (1.9 MB): BusinessCard.indd, Links, Logos, BusinessCard.mex, README.txt.

## Related
- [[invent-overview]]
- [[invent-setup-tab]]
- [[invent-export-package]]
- [[invent-variable-logic]]
- [[build-an-event-programme-product-end-to-end]]
- [[mex-file-format-anatomy]]
