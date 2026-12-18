---
title: "Create an adjustable business card design | IV_008_TASK"
source: "infigo-academy"
url: "https://academy.infigo.net/p/331/create-an-adjustable-business-card-design-iv_008_task"
type: "article"
date: "2022-12-15"
tags: [invent, exercise, business-card, resource-set, dropdown-variable, variable-logic]
relevance: "low"
---

## Summary
A practice task (no video) combining earlier Invent tutorials: make the reverse of a business card variable with background colour options, a logo that auto-switches by background, and several corner-graphic options. Sample files come from a download link on the page (not captured).

## Key takeaways
- Required build: three Resource Sets - a `Color Set` (two colours, example Navy RGB 0|46|71 and White RGB 255|255|255), a `Clipart Set` of two logo options, a `Clipart Set` of corner graphics.
- Three dropdown variables, one per Resource Set.
- Enable the logo and graphic image fields on the canvas and link each field image to its variable.
- Hide the logo variable from the form (remove it from the form entry list) so only logic changes it.
- Logic: if background colour equals white then show the colour logo; for any other background, show the white logo.
- Test: white background shows the colour logo; the corner graphic switches between options; changing background colour restores the white logo.

## Related
[[dropdown-variables-clipart-resource-sets]] [[creating-and-utilising-a-colour-set-resource-set]] [[setting-up-basic-variable-logic-in-invent]] [[building-a-form-in-invent-for-use-in-megaedit]]
