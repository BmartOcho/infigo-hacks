---
title: "Font Resource Set | IV_011"
source: "infigo-academy"
url: "https://academy.infigo.net/p/334/font-resource-set-iv_011"
type: "tutorial"
date: "2023-01-19"
tags: [invent, font-set, resource-set, dropdown-variable, fonts, licence, os-fonts]
relevance: "high"
---

## Summary
Create a Font Set resource in Invent, expose it through a dropdown variable, and link a text frame's font to that variable.

## Key takeaways
- `Add Resource Set` > font set; name it. Fonts give users more choices and can be assigned to dropdown variables to change e.g. a text property's font dynamically.
- Two ways to add fonts: `Upload Fonts` (local files) or `Get OS Fonts` (reads all locally installed fonts; can take a while; select from the list, then `Add Selected Fonts`).
- Supported font file types stated as `ttf` and `oft` (page wording; likely a typo for otf).
- A licence confirmation popup appears when adding fonts; you must own the licence or use licence-free fonts. Adobe Cloud Fonts are not supported.
- `Save`, then create a dropdown variable linked to the Resource Set.
- Link to a frame: select frame > `Properties` > `Enable` > `Font Options` section > link to the font variable.
- Export MEX, import to product, launch; a font dropdown appears in the form and changes the linked fields.

## Related
[[text-library-resource-set]] [[number-variables]] [[dropdown-variables-clipart-resource-sets]]
