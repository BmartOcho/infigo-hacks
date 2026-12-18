---
title: "Image Variables & Clipart Resource Sets | IV_005"
source: "infigo-academy"
url: "https://academy.infigo.net/p/328/image-variables-clipart-resource-sets-iv_005"
type: "tutorial"
date: "2022-12-14"
tags: [invent, image-variable, clipart-set, image-options, upload, media-album, constraints]
relevance: "high"
---

## Summary
Builds an Image variable (form control letting the user pick an image) linked to a Clipart Set and to an image frame, with options for uploads and image albums.

## Key takeaways
- Create the Clipart Set as in the clipart tutorial: `Resources` > `Add Resource Set` > `Clipart Set`, name, accessibility level, `Add Images / PDF`, `Save`.
- `Variables` > `Add Variable` > `Image Variable`; enter a variable name.
- Image Options on the variable:
  - `Required` - choosing an image is mandatory.
  - `Allow Media Album Selection` - user can pick previously uploaded media in MegaEdit, not only media linked to this template.
  - `Allow Image Upload` - user can upload new files from the form entry.
  - `Allow All Clipart Albums` - pick from any clipart album in the user's MegaEdit configuration.
  - `Allow Clipart Resource Sets` - choose Invent resource sets in this template; selecting a set gives access to all resources in it.
- Also configurable: Transformation options (what users may do to the element) and default resources.
- Image frame: select the frame > `Properties` > `Enable` > `Image` > `Type` = `Variable` > pick the variable. `Constraints` set how much the user can modify the image.
- In MegaEdit the form shows `Select Image` with `Cliparts` (pick your Clipart Set) and `Images` (image albums / upload) options; image albums and upload only work if the product setup allows them.
- Workflow: `Export` > `Start Validations` > `Export`, then `MEX Import` > upload icon > `Import`, launch the product.

## Related
[[dropdown-variables-clipart-resource-sets]] [[invent-image-variable-clipart-set-resolution]] [[creating-and-utilising-a-colour-set-resource-set]]
