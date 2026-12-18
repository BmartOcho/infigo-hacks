---
title: "Adding user instructions to MegaEdit | ID:ME_025"
source: "infigo-academy"
url: "https://academy.infigo.net/p/323/adding-user-instructions-to-megaedit-idme_025"
type: "tutorial"
date: "2023-01-11"
tags: [megaedit, instructions, instruction-panel, editable-content, loading-screen-hints, content-templates]
relevance: "medium"
---

## Summary
How to show an instruction popup when the editor launches and how to customise the hint text on the editor loading screen. Content comes from Editable Content blocks, so it is storefront-managed rather than in the MEX.

## Key takeaways
- Enable per product: `MegaEdit Products > Edit > Instructions` tab, tick `Catfish.Editor.InstructionPanel`, `Save changes`. This pops up a box at editor launch.
- Content: `Editable Content`, section `Products and Editors`, field `Infigo Editor Instruction Panel` > `Edit`. Three body editors: `Rich Editor` (word-processor style; pictures, hyperlinks), `Code Mirror Editor` (raw HTML), `Content Templates` (block builder; recommended).
- Gotcha: some Content Template features, such as the slider, may not work inside MegaEdit instructions. A YouTube video embed was shown working.
- Loading screen hints: Editable Content block `MegaEdit Loading Screen Hints` > `Edit`. Defaults exist; add/edit/remove, but each hint must stay a bulleted line. `Save and Continue Edit`. A random hint is displayed at the bottom of the loading screen.
- The instruction panel block is shared across products that enable it (single block).

## Related
[[branding-the-megaedit-editor]], [[managing-the-megaedit-left-pane]]
