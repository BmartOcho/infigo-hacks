---
title: "What is Spread Behaviour in Invent? | IV_Logic_001"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1269/what-is-spread-behaviour-in-invent-iv_logic_001"
type: "tutorial"
date: "unknown"
tags: [invent, spread-behaviour, group, group-master, indesign, whitespace, hide-fields]
relevance: "high"
---

## Summary
Introduces Invent's spread behaviour: controlling how a grouped set of fields reacts when one of them is hidden or empty. Aimed at template builders who want layouts (e.g. a business card contact block) to close up gaps automatically. Demonstrated on a pre-built example; setup is covered in [[configuring-spread-behaviour-in-invent]].

## Key takeaways
- Spread behaviour applies to a **group** of fields (an InDesign group enabled in Invent).
- Three behaviours it can control:
  - shift remaining fields to fill gaps left by hidden fields;
  - automatically hide fields based on a **group master** field;
  - automatically hide fields if their contents are empty.
- Example 1 (gap fill): removing the email value from a business card makes the phone number and everything below move up; putting the email back shifts them down again.
- Example 2 (group master): a static label "T" and the phone number are two separate fields. Hiding the phone number (the master) also hides the "T", which lets the address below move up into the space.
- Lives in the Invent InDesign panel (template side); the behaviour runs at runtime in the editor.
- The Academy "step by step guide" for this article is unavailable; content comes from the video transcript only.

## Related
[[configuring-spread-behaviour-in-invent]], [[group-master-behaviour-in-invent]], [[horizontal-andor-vertical-spread-behaviour-in-invent]], [[what-is-variable-suppression-in-invent]], [[invent-variable-logic]]
