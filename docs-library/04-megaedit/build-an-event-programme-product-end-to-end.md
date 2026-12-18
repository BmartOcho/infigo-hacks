---
title: "Build an Event Programme Product, End to End"
source: "infigo-academy"
url: "https://academy.infigo.net/p/3925/build-an-event-programme-product-end-to-end"
type: "tutorial"
date: "2026-10-20"
tags: [invent, megaedit, per-page-form, text-library, fit-to-box, dropdown-variable, multi-page, mex-import]
relevance: "high"
---

## Summary
17-step build of a four-page A5 event programme: cover photo (upload or clipart), text fields, a Text Library-driven welcome dropdown, fit-to-box long text and a separate form per page. Builds on the business card guide.

## Key takeaways
- Design: four single pages (not spreads), A5 148 x 210 mm, 3 mm bleed, `Background` (locked) and `Editable` layers, fixed line height. Variables on master (parent) pages are ignored; put editable frames on document pages.
- Text Library: Resources > `Add Resource Set` > `Text Library` (second row of set types). Each option has `Key` and `Text` > `Add New Text`. Tick "Selecting this option will automatically create a dropdown variable for these resources" and Invent creates a Dropdown variable of the same name.
- Map a text frame to the dropdown: Enable, then `Mapped` Type `Variable`, choose the dropdown. Leave Fit to box off if the frame fits the longest option.
- Image Variable `CoverPhoto`: `Allow Image Upload` and `Allow Clipart Resource Sets`.
- `Mode` `Multi Line` for long text; `Single Line` for short fields.
- `Fit to box` plus `Fit to box Wrapping` on frames the customer can lengthen. Without Wrapping a long paragraph is squeezed onto one line in tiny type. Fit to box also grows text when customer deletes text, so size frames for default text. Related: `Fit Width by Tracking`.
- Per-page forms: Variables > `Setup Forms` > `Switch` > `Per Page Form` > `Select`. Page lists start empty: for each variable in `Variable Pool` click `Use`, choose `Location` (e.g. `Bottom of Page: 3`), `Add`, then Save. Customer sees only fields for the current page.
- Setup > Field: untick `Allow adding text fields` and `Allow adding image fields`. Setup > Image: `Minimum Image Resolution` (150 in example) warns when placed-size resolution is below it.
- Export, product creation and re-import (`Mex Import`, `Update product image` unticked) as in the business card build.
- Page count limits: see "How to Add a New Page?" in MegaEdit Problem Solvers (referenced, not detailed here).

## Related
- [[build-a-business-card-product-end-to-end]]
- [[invent-setup-tab]]
- [[invent-centrally-managed-dropdowns]]
- [[invent-variable-logic]]
- [[invent-export-package]]
