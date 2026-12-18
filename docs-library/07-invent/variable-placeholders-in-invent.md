---
title: "Variable Placeholders in Invent | IV_018"
source: "infigo-academy"
url: "https://academy.infigo.net/p/499/variable-placeholders-in-invent-iv_018"
type: "tutorial"
date: "2023-05-23"
tags: [invent, variable-placeholder, text-frame, multi-variable-frame, indesign]
relevance: "high"
---

## Summary
Explains how to place several Invent variables inside one text frame (e.g. a business card where most text sits in one frame) using variable placeholders inserted at the text cursor position.

## Key takeaways
- The frame must be enabled (dynamic) on the Invent `Properties` tab first.
- Double-click inside the frame to position the text cursor; the Properties tab then switches to `Text Selection Options` with a variable dropdown and an `Add` button.
- Variables must already exist (create them first).
- The inserted placeholder copies font and formatting of the selected/nearby text; the original text is then redundant and can be deleted (unless it should remain in the final product).
- Different placeholders in the same frame can have different formatting (e.g. different colours); user input in MegaEdit takes the formatting of the placeholder.
- If no default/placeholder text is defined on the variable, the area is blank until filled.
- Workflow: select frame > enable > cursor in frame > pick variable > `Add` > repeat > export MEX > import to MegaEdit.

## Code / config snippets
None.

## Related
[[invent-variable-logic]] [[regex-text-manipulations]] [[renaming-frames-in-invent]]
