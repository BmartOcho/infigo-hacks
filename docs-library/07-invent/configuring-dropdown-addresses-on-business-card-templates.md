---
title: "Configuring Dropdown Addresses on Business Card Templates"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2393/configuring-dropdown-addresses-on-business-card-templates"
type: "article"
date: "unknown"
tags: [invent, dropdown-variable, text-resource, address, business-card, mex-export, inventcsvmapperdata]
relevance: "high"
---

## Summary
Walkthrough for adding an address-selection dropdown to a business card Invent template using a text resource set and a dropdown variable, keeping the original two-line address layout.

## Key takeaways
- Key settings:
  - **Text Resource**: in the InDesign/Invent environment; holds the full addresses as text; the first address is set as the **key** address.
  - **Dropdown Variable**: created in Invent and linked to the Text Resource Set.
  - `InventCsvMapperData`: previously used for customer-specific data; now applied to address management (the article gives no detail beyond that).
- Steps:
  1. Open the InDesign template.
  2. Add a Text Resource, entering the full addresses as text; set the first address as the key.
  3. Create a Dropdown Variable linked to the Text Resource Set.
  4. Add a new text box where the selected address appears; set its type to **Variable** and assign the dropdown variable.
  5. Remove old City / State / Zip variables if applicable.
  6. Export the MEX from Invent; upload it to the product and test the dropdown.
- Use cases: customer-supplied address lists (e.g. from Excel), keeping the InDesign layout.

## Related
[[configuring-business-card-address-formatting]], [[invent-centrally-managed-dropdowns]], [[invent-logic-field-actions-set-text]], [[invent-export-package]]
