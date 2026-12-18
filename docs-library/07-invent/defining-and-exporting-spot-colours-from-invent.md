---
title: "Defining and exporting spot colours from Invent | IV_019"
source: "infigo-academy"
url: "https://academy.infigo.net/p/669/defining-and-exporting-spot-colours-from-invent-iv_019"
type: "tutorial"
date: "2023-07-27"
tags: [invent, spot-colour, colour-resource-set, colour-variable, mex-export, megaedit-spot-colour-categories]
relevance: "high"
---

## Summary
Shows where spot colours can be defined in Invent (colour resource set, colour variable default, field property colours) and what lands in MegaEdit after MEX import: one or more spot colour categories applied automatically to the product.

## Key takeaways
- Define a spot colour: colour resource set > `Edit` > `Change Color` > enable `Spot Colour` and give it an independent name (RGB value is saved as the spot colour). The same control exists when adding a new colour.
- Spot colours can also be defined as: the default colour of a colour variable, and a static colour on a field property (e.g. `text color`); same method.
- Colour variable `Mode` options include RGB, CMYK, a specific resource set, and `Spot Colour`. `Spot Colour` mode draws ALL spot colours in the template regardless of where defined. Linking to a resource set lists only that set's colours (spot or not).
- On MEX import into MegaEdit, spot colour categories are created and applied automatically:
  - category named after the colour resource set (e.g. `Colours`) holds the spot colours defined in that set
  - category `Standard` holds spot colours defined elsewhere (variable defaults, field properties)
- Where to inspect in admin: product MegaEdit config > `Spot Colours` tab; and `MegaEdit General Data` > `Spot Colour Categories` > `Configure` per category.
- A field background linked to the Spot Colour variable lets the end user choose any defined spot colour.

## Code / config snippets
None.

## Related
[[invent-export-package]] [[mex-file-format-anatomy]] [[invent-variable-logic]]
