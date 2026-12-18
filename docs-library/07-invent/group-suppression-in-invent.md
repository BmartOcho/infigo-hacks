---
title: "Group suppression in Invent | IV_023"
source: "infigo-academy"
url: "https://academy.infigo.net/p/905/group-suppression-in-invent-iv_023"
type: "tutorial"
date: "2023-11-21"
tags: [invent, group-suppression, groups, group-master, spread-behaviour, hide-if-placeholder-empty]
relevance: "high"
---

## Summary
Shows how to make fields hide, and neighbours move to fill the gap, when optional fields are left empty (business card with phone/mobile/email), using InDesign groups, a group master and spread behaviour in Invent.

## Key takeaways
- Built on InDesign groups (right-click > `Group`; nested groups allowed). Rename groups in the Layers panel (optional but recommended).
- A group can only be enabled in Invent `Properties` if EVERYTHING in it (all fields and nested groups) is enabled. A group enabled this way exposes spread behaviour and master behaviour.
- Group master: the master field's behaviour is mimicked by the others in the group. Set the master and tick `hide if placeholder is empty`: if the master text is empty, the whole group (e.g. label letter plus value) disappears.
- Spread behaviour options: no spread, vertical, horizontal, or both. Fields in the group reposition along the selected axis(es) when space is freed (e.g. email group moves up when Title is empty; mobile moves left when phone removed; address moves up when both phone numbers removed).
- Example hierarchy: telephone group (label+number), mobile group (label+number), combined phone group (both), main group (phones plus address) for vertical spread.
- Export template and import into MegaEdit as usual.

## Code / config snippets
None.

## Related
[[configuring-advanced-grouping-in-infigo-invent-for-indesign]] [[invent-variable-logic]] [[renaming-frames-in-invent]]
