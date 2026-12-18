---
title: "Configuring image variables to accept clipart, uploaded images or both in Invent | IV_024"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1009/configuring-image-variables-to-accept-clipart-uploaded-images-or-both-in-invent-iv_024"
type: "tutorial"
date: "2024-01-15"
tags: [invent, image-variable, clipart, media-albums, image-upload, clipart-resource-set, regex-filter]
relevance: "high"
---

## Summary
Lists the options on an Invent image variable that control whether end users can choose clipart, their own uploaded images, previously uploaded albums, or a mix, and shows how the choices appear in the MegaEdit editor.

## Key takeaways
- Create via Variables tab > `Add variable` > image variable. Options:
  - `Allow Media Album Selection` - user can pick images previously uploaded on the storefront (their account albums)
  - `Allow Image Upload` - user can upload new images
  - `Allow all Clipart Albums` - access every clipart album assigned to the product in MegaEdit
  - `Allow Clipart Resource Sets` - one checkbox per clipart-type resource set defined in the Invent template
  - `Allow External Clipart Albums` - name of an existing Infigo clipart album (e.g. an album called "logos") to pre-link the variable, avoiding manual assignment later
  - `Clipart Media Filter` - regular expression so only matching clipart is shown
- Each option applies only to that specific variable. Default values are set at the bottom of the variable's settings; frame is empty by default.
- Clipart sets can be created in Invent or applied to the product later in MegaEdit.
- Link the variable to the image frame on the Properties tab, then export MEX.
- In the editor, `Select Image` offers Cliparts (album dropdown then image grid), Images (existing albums, `Home` > `Images`), and `Upload Image`; options shown depend on what is enabled.

## Code / config snippets
None.

## Related
[[invent-image-variable-clipart-set-resolution]] [[invent-centrally-managed-dropdowns]] [[batch-mode-in-invent]]
