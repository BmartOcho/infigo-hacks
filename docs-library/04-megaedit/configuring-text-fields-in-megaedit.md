---
title: "Configuring text fields in MegaEdit | ID:ME_009"
source: "infigo-academy"
url: "https://academy.infigo.net/p/312/configuring-text-fields-in-megaedit-idme_009"
type: "tutorial"
date: "2022-11-22"
tags: [megaedit, text-field, fonts, font-sets, details-tab, placeholder-text, emulate-user-mode, positional-warnings]
relevance: "high"
---

## Summary
How to enable fonts for a MegaEdit product and configure text fields: placing and transforming a frame, the text option tabs, and the Details tab that restricts what customers can change. Includes placeholder text and the positional-issue warning.

## Key takeaways
- Fonts must be enabled per product first: `MegaEdit Products > Edit > Font` tab, select a font set (default set `Infigo Default Fonts`), `Save changes`. The editor font selector lists only fonts from the selected sets. Custom font upload is a separate tutorial.
- Add a text frame by dragging from the `Add Text` button (under `Fields`). Resize via black boxes, rotate via offset square above top centre, reposition by dragging.
- Double-click opens Text Options. Tabs: text options (font selector, bold/italic, colour, horizontal/vertical alignment, scale slider and font size input, reorder, delete, duplicate, fit text to frame, clear formatting, `save current text format as default text format`); `Advanced Text Options` (force upper or lower case, line height, character/word/paragraph spacing); `Border and Background Options` (border style/colour/corner radius, background colour with opacity); `Shadow Options`; `Details`.
- `Details` tab (admin-critical) enables or disables each customer option: disable the popup entirely, disable move/rotate/resize, `Do Not Select`, `Do Not Delete`, restrict movement direction, `Help text`, and `Placeholder Text` (shown when the frame has no text).
- Example lockdown: fixed position, no resize, popup disabled, delete blocked, but selectable so the customer can still overwrite the text.
- Admins always see all options; use `Menu > Emulate User Mode` to verify the customer view.
- Positional issues (frame outside canvas) give a yellow warning with a popup; customer can ignore it or proceed to basket. To disable the check entirely: `Menu > Product options > General field features > Do not check for positional issues`.
- Template configuration, saved with the product default layout.

## Related
[[configuring-image-fields-in-megaedit]], [[fonts-in-megaedit]], [[placeholders-in-megaedit]], [[create-a-basic-dynamic-letter-template]]
