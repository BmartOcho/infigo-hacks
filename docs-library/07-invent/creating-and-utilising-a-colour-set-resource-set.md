---
title: "Creating and utilising a Colour Set resource set | IV_006"
source: "infigo-academy"
url: "https://academy.infigo.net/p/329/creating-and-utilising-a-colour-set-resource-set-iv_006"
type: "tutorial"
date: "2022-12-14"
tags: [invent, colour-set, color-variable, resource-set, field-background, properties-tab]
relevance: "high"
---

## Summary
Create a Colour Set resource, a Color variable that sources from it, and link the variable to the background of an image or text field so users change colours via a form picker.

## Key takeaways
- `Resources` > `Add Resource Set` > `Color Set` (a resource group of colours used to set a property value or dynamically change colour properties, e.g. text colour, field background colour).
- Add colours: UI name, `Select Color` (picker, RGB or CMYK), `Select`, `Add Color`; multiple entries per set; `Save`.
- `Variables` > `Add Variable` > `Color Variable`; name it. Mode options: `RGB`, `CMYK`, `RGB & CMYK` (customer gets a colour picker/input) or `Resources` (link to a Color Set; then choose the set and a default value).
- Link to a field: select the image or text field > `Properties` > `Enable` > `General` tab > `Background Type` dropdown = `Variable` > pick the variable.
- Gotcha: for an image field, the image needs a transparent background for the background colour to show. The example resizes the frame to cover the whole canvas as an alternative to Background Selection.
- Re-export and re-import MEX (`MEX Import` in product MegaEdit config), launch; the colour selector opens a window listing the set's colours.

## Related
[[creating-and-utilising-background-resources]] [[setting-up-basic-variable-logic-in-invent]] [[create-an-adjustable-business-card-design]]
