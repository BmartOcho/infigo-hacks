---
title: "Custom Data Category"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1656/custom-data-category"
type: "tutorial"
date: "2026-11-10"
tags: [custom-data, custom-data-category, csv-upload, department, sort-column, delete-all-data, invent-dropdowns, platform-admin]
relevance: "high"
---

## Summary
Platform-admin guide to creating a Custom Data category: a central CSV-backed list of records that Infigo Editor products and Invent/MegaEdit drop-downs can read. Covers create, department limit, upload, sort, edit, download, replace and test.

## Key takeaways
- Path: `Configuration > Resources > Custom Data`. If missing from the menu, ask Customer Support to enable it for the admin role.
- Create: `Add new record`; fields `Id` (leave 0), `Name` (letters and numbers only; other characters stripped, e.g. `SiteAddresses`), `Store Location` (leave empty), `Type`; then `Insert`. Only `Type` = `Default` works with products and templates; `Cost code` is a different type (not covered). Type cannot change after creation.
- Note the category `Id` before use in Invent: Invent asks for it.
- `Manage` opens the Custom Data Category page. `Department Selection` + its Save button limits records to one department. Set it BEFORE uploading; records are stored against the department set at upload. Changing it later makes the category look empty until re-upload.
- Upload: only `.csv`; headings in row 1, each row a record, each column a field. A non-CSV gives "0 records". Upload ALWAYS adds, never replaces (same file twice = duplicates).
- `Current data` shows `Total Count`, 10 per page, `Search`/`Reset`. The page shows, edits and downloads up to 10,000 records.
- Order: `Sort Column` list (from uploaded headings) + `Sort Descending` + Save. Compared as text: zero-pad numbers (010, 020 ... 100). Re-choose after Delete all data or a file lacking the column.
- Per-record `Save` and `Delete` (delete is immediate, no confirm). `Download CSV file` saves up to 10,000 records.
- Replace whole list: Download (backup) > `Delete all data` (immediate; with a department only that department's records) > upload new CSV > re-pick Sort Column. Products show an empty list meanwhile.
- `Test` messages: "Success"; "The index does not exist" (no data yet, normal before first upload / after delete); "The elastic search server is inaccesible" (sic) = contact Customer Support (platform-level service, nothing to enable on your storefront).
- Column headings must match product field names for Infigo Editor products.

## Related
[[setting-up-custom-data-on-an-infigo-product]], [[invent-centrally-managed-dropdowns]]
