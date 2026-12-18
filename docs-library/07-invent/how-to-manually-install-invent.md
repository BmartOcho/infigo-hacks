---
title: "How to manually install Invent"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1586/how-to-manually-install-invent"
type: "article"
date: "2023-02-16"
tags: [invent, install, manual-install, zxp, cep, playerdebugmode]
relevance: "medium"
---

## Summary
Fallback installation of the Invent plugin on Windows and macOS when the extension-manager install fails. Requires InDesign 16.4 or later.

## Key takeaways
- Prerequisite: InDesign upgraded to 16.4+.
- Both OSs: rename the plugin `.zxp` to `.zip` and unzip into its own folder.
- Windows: move the folder to `C:\Program Files (x86)\Common Files\Adobe\CEP\extensions\`; in `regedit` go to `HKEY_CURRENT_USER/Software/Adobe/CSXS.11`; add a String Value named `PlayerDebugMode` with value `1`.
- macOS: move the folder to `~/Library/Application Support/Adobe/CEP/extensions` (Finder > Go to folder); in Terminal run the `defaults write` command below. Some users report the OS X unzip utility fails and needed another unzip tool.
- If it still fails, raise a support ticket.

## Code / config snippets
```
defaults write com.adobe.CSXS.11 PlayerDebugMode 1
```

## Related
[[downloading-installing-and-enabling-invent]] [[invent-install]]
