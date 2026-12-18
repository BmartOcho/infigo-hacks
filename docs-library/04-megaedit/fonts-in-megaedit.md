---
title: "Fonts in MegaEdit | ID:ME_019"
source: "infigo-academy"
url: "https://academy.infigo.net/p/319/fonts-in-megaedit-idme_019"
type: "tutorial"
date: "2023-01-09"
tags: [megaedit, fonts, font-categories, webfonts, generate-font-data, bold-italic, font-family, general-data]
relevance: "high"
---

## Summary
Complete guide to uploading custom fonts to MegaEdit: file requirements, font category setup, manual and automatic (zip) install, naming conventions for web and bold/italic variants, generating font data, linking variants to the editor's bold/italic buttons, and assigning to products.

## Key takeaways
- Requirements: a print-ready font (TrueType `.ttf`; some Type1/Type3 supported; must be embeddable) plus web-ready versions (best `.woff`, `.ttf`, `.otf`, `.svg`, `.eot`). Do not reuse the print TTF for web; generate web versions with Font Squirrel (use "expert", one font at a time, tick legal web-embedding box) or Transfonter. Licence must cover printing and `@font-face`.
- Location: `MegaEdit General Data > Font Categories > Add new record`, `Insert`, `Configure`. Infigo ships `Infigo Default Fonts` (12 fonts, open production licence). Recommended: one category per font family when reused on many products. Page tags are not supported for font categories (ignore).
- Manual install naming: print file name sets the font name and must not start with `web_` or `baseFont_`. Web files: `web_{print name}.{ext}` (e.g. `web_Aldo_Open-WebFont.woff`). Font family names: alphanumeric, hyphens, underscores only; underscore shown as a space in the user dropdown.
- Automatic install: upload the zip from Font Squirrel's optimized package (exactly one font per zip); files are extracted and named automatically.
- `Generate Font Data` button builds the font configuration; it overwrites the previous configuration each press and is only re-read on the next press, not when files change. `Edit` lets you change `Font Family` name; do not change the PrintFile name (links to uploaded data).
- Built-in fonts: Times, Courier, Helvetica (add via dummy-file buttons; always support bold/italic; delete dummy to remove).
- Variants: choose type radio (Normal, Bold, Italic, Bold + Italic) before upload; prefixes `b_`, `i_`, `bi_` (web versions `web_b_...`). Existing prefix on a file overrides the radio button. All-Normal uploads show as separate list entries with bold/italic buttons disabled. To link variants to the UI buttons, give every variant an identical `Font Family` name. Not every variant is required, but have a normal one.
- Assign: `MegaEdit Products > Edit > Font` tab, tick category, `Save changes`.
- After changes: `Clear` / `Clear cache` (admin cache) and clear browser cache before relaunching the editor.

## Related
[[configuring-text-fields-in-megaedit]], [[spot-colours-in-megaedit]], [[megaedit-scripts-config]]
