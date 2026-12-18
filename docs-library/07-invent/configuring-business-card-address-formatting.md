---
title: "Configuring Business Card Address Formatting"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2402/configuring-business-card-address-formatting"
type: "article"
date: "unknown"
tags: [invent, dropdown-variable, text-resource, address, business-card, two-line, mex-export]
relevance: "high"
---

## Summary
Guide to showing a business card address on two lines (street/floor, then city/state/postal code) via a single dropdown variable fed by a text resource, replacing separate City/State/Zip fields.

## Key takeaways
- Key settings:
  - **Text Resource**: holds the full address text with proper line breaks.
  - **Dropdown Variable**: linked to the text resource set containing the address list.
  - **Form Configuration**: remove City, State and Zip fields (and obsolete variables such as old Address 1 + 2) so only the combined address dropdown remains.
- Format: line 1 = Address 1 + Address 2 (street and floor); line 2 = City, State (2-letter code), Postal Code.
- Steps: update/add the Text Resource with two-line addresses; create a Dropdown Variable linked to it; assign it to a text box big enough for two lines; remove separate City/State/Zip fields in the product's form settings; export the MEX; import it to the product and verify two-line display; tune font styling and line spacing in InDesign if needed.
- Result: addresses spread across 2 lines, all in one centralised dropdown.

## Related
[[configuring-dropdown-addresses-on-business-card-templates]], [[invent-centrally-managed-dropdowns]], [[invent-export-package]]
