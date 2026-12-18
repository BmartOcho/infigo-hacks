---
title: "Regex Text Manipulations | IV_016"
source: "infigo-academy"
url: "https://academy.infigo.net/p/495/regex-text-manipulations-iv_016"
type: "tutorial"
date: "unknown"
tags: [invent, regex, text-variable, text-manipulation, phone-number, input-formatting]
relevance: "high"
---

## Summary
Shows how to attach Regex Text Manipulation rules to an Invent text variable so user input is automatically reformatted (example: 10-digit phone number). Explains the three regex fields and gives a full worked phone-number configuration. Aimed at template builders who want consistent data formats.

## Key takeaways
- Lives on an Invent **text variable** (Variables tab > add/edit a text variable); a `Regex Text Manipulation` section appears at the bottom left of the variable dialog. It is stored in the MEX and runs in the MegaEdit editor.
- The section lists applied rules, offers a set of predefined default manipulations (e.g. a 10-digit phone number) picked from a dropdown then `Add`; each rule has `Edit` to tweak it, and `Add a regex text manipulation` at the bottom to define your own.
- Each rule has three fields:
  - `Condition Regular Expression` - gatekeeper; the manipulation only runs if the current value matches. If no match the value is left untouched.
  - `Replacement Regular Expression` - slices the value into capture groups `(...)` referenced as `$1`, `$2`, ...; optional groups (`?`) give an empty `$n` if unmatched.
  - `Replacement String` - rebuilds the text from literals plus `$1`, `$2`, `$3`.
- Phone example: reformatting only happens once exactly 10 digits are entered (condition fails until then, so typing is not disturbed). Typing more than 10 characters reverts because of the 10-character limit in the condition.
- If a trailing group is empty the replacement string leaves a trailing space; tighten the pattern or replacement string to remove it.
- Remember to link the variable to the frame on the artwork, then export MEX and import to MegaEdit.
- Regex is generic (not Infigo specific) - external resources apply.
- Other use cases listed: normalising spaces/punctuation (postcodes, IDs), splitting an input into country/area/subscriber parts.

## Code / config snippets
```
Condition Regular Expression:   ^\s*(?:[0-9]\s*){10}$
Replacement Regular Expression: ^(\d{3})(\d{1,3})(\d{1,4})?(\d{1,4})?
Replacement String:             ($1) $2-$3 $4
```
Input `0123456789` becomes `(012) 345-6789`.

## Related
[[invent-variable-logic]] [[invent-setup-tab]] [[variable-placeholders-in-invent]]
