---
title: "Full Variable Suppression | IV_Logic_007"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1275/full-variable-suppression-iv_logic_007"
type: "tutorial"
date: "unknown"
tags: [invent, variable-suppression, full-suppression, separators, pipe, text-field]
relevance: "high"
---

## Summary
Covers the `Full` variable suppression option, intended for separators (e.g. pipe symbols) between several variables in one text field so formatting stays clean however many variables are blank.

## Key takeaways
- Primary use case: separator characters (the example uses a pipe `|`) between different variables in one text field.
- Why not `Left`/`Right`: they can leave a leading separator, a trailing separator, or two separators together.
- With `Full` suppression, whichever variable(s) are removed the result always has a clean start, a clean end, and only one separator between remaining variables.
- Example: removing the "T" variable reformats the line; removing all but one variable leaves no pipes at all.
- Enabled in the same variable suppression section as Left/Right ([[what-is-variable-suppression-in-invent]]).
- Step-by-step guide unavailable; content from transcript.

## Related
[[what-is-variable-suppression-in-invent]], [[left-and-right-variable-suppression]]
