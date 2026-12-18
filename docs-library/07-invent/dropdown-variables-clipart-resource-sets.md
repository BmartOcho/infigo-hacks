---
title: "Dropdown Variables & Clipart Resource Sets | IV_004"
source: "infigo-academy"
url: "https://academy.infigo.net/p/327/dropdown-variables-clipart-resource-sets-iv_004"
type: "tutorial"
date: "2022-12-13"
tags: [invent, clipart-set, dropdown-variable, image-field, constraints, resource-set, properties-tab]
relevance: "high"
---

## Summary
Creates a Clipart Set, auto-generates a dropdown variable linked to it, and maps an image field on the canvas to that variable so the user changes the image from a form dropdown.

## Key takeaways
- Definitions: variables build the form (text, boolean, dropdown, ...); resources are asset collections (backgrounds, cliparts, fonts, ...).
- Create: `Resources` > `Add Resource Set` > `Clipart Set`; name; accessibility level (administrators only, or administrators and users); `Add Images / PDF`; order of items can be changed and sets the display order in MegaEdit.
- A Clipart Set becomes a Clipart Category with clipart items in Infigo after import.
- Checkbox to automatically create a dropdown variable linked to the set (optional; variables can also be created separately).
- Dropdown variable `Mode`: `Value` (manually enter options) or `Resource` (pick one of the Invent resource sets, then choose a default resource).
- Image field setup: select the frame > `Properties` tab > `Enable` (makes it a variable field controlled by Invent/MegaEdit). Options split into `Image` settings and `General` settings.
- To make the image dynamic: `Image` tab > `Type` = `Variable` > choose `Variable` > `Mode` = `Media and Cliparts` (enables both resource types).
- Image constraints (bottom of Image tab): limit transformations (flip, rotate), `allow fit without cropping` (resize within frame, good for logos), enable/disable effect adjustments and opacity.
- General tab (frame-level): background, disable field deletion, transformation commands; tick/untick capabilities per frame.
- Validation gotcha: a validation error "field does not have general setting background set correctly" was fixed by setting the General > `Background` to `unlinked` when no variable is linked.
- Test with menu > `emulate user mode` in the editor; a frame with "do not select" enabled cannot be interacted with, so the user only has the form dropdown.
- MEX import must go into a product already of MegaEdit type; canvas/stock/output need not be predefined.

## Related
[[image-variables-clipart-resource-sets]] [[creating-and-utilising-background-resources]] [[setting-up-basic-variable-logic-in-invent]] [[invent-image-variable-clipart-set-resolution]]
