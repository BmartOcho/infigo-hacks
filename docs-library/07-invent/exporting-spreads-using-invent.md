---
title: "Exporting Spreads using Invent | IV_020"
source: "infigo-academy"
url: "https://academy.infigo.net/p/843/exporting-spreads-using-invent-iv_020"
type: "tutorial"
date: "2023-10-16"
tags: [invent, spreads, booklet, cover-type, page-type, mex-export, validation]
relevance: "high"
---

## Summary
Explains how to export InDesign page spreads from Invent into MegaEdit templates, including single-page vs booklet output and cover handling. The Academy page offers downloadable sample InDesign and MEX files for each configuration.

## Key takeaways
- Location: Invent `Setup` tab > `Other/MIS` sub-tab, bottom of the page: `Page Type`, `Cover Type`, and a `booklet editable inside` option.
- `Page Type`: `Single` (individual pages, even if the InDesign file uses spreads) or `Booklet` (spreads kept).
- `Cover Type` (Booklet only): `No Cover`; `Single Cover` (front and rear cover on one spread); `Split Cover` (front and rear covers on separate pages at either end).
- For some choices (e.g. Single Cover) a checkbox asks whether the cover's inside pages are editable or not editable.
- Extra export validation applies; e.g. booklet with Single Cover reports that all pages must be double spreads. Use `Start validations` on the Export tab.
- Sample set on the Academy page: Single Pages; Spread exported as Single pages; Booklet No Cover; Booklet Single Cover (Not Editable / Is Editable); Booklet Split Cover (Not Editable / Is Editable).

## Code / config snippets
None.

## Related
[[invent-setup-tab]] [[invent-export-package]] [[invent-mex-export-troubleshoot]]
