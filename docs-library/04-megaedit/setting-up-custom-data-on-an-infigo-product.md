---
title: "Setting up Custom Data on an Infigo Product"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1674/setting-up-custom-data-on-an-infigo-product"
type: "tutorial"
date: "2026-11-10"
tags: [custom-data, infigo-editor, legacy-editor, save-data-item, custom-data-category, csv, field-lookup]
relevance: "medium"
---

## Summary
Attach a Custom Data category to a legacy Infigo Editor product so customers type in a field, pick a matching record and have the product's fields filled. Page notes MegaEdit and Invent are the way forward for new products.

## Key takeaways
- Applies to the Infigo Editor product type (legacy). Check `Catalogue > Product Types` lists it; for Invent/MegaEdit drop-downs use [[invent-centrally-managed-dropdowns]].
- CSV column headings must exactly equal the product's field names (e.g. Name, JobTitle, Email).
- Product setup: `Catalogue > Product Types > Infigo Editor > Infigo Editor Products` > Edit > `Infigo Product Info` tab > `Custom Data Category` list > Save. Set per product.
- Customer UI: `Save Data Item` button appears only when the product has a Custom Data Category. Typing in a field shows matching records (first 10 by default), searching the CSV column named like the field; clicking fills the fields.
- `Save Data Item` creates ("Created a new entry.") or updates ("Updated entry.") a record; any customer who can open the product can do this and the list is shared - download backups.
- Troubleshooting: no button/records = no category or wrong department; duplicates = CSV uploaded twice (`Delete all data`); some fields not searching = missing same-named column or a `Custom Data Trigger` list limiting fields (ask Customer Support).

## Related
[[custom-data-category]], [[invent-centrally-managed-dropdowns]]
