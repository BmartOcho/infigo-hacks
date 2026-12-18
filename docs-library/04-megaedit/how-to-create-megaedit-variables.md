---
title: "How to Create MegaEdit Variables"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2661/how-to-create-megaedit-variables"
type: "tutorial"
date: "unknown"
tags: [megaedit, megaedit-variables, variable-sets, session-context, constraints, regex, admin]
relevance: "high"
---

## Summary
Admin walkthrough for creating a MegaEdit variable set: name it, pick a session context type, add variables (text, image, ...), choose each variable's context, and set constraints. Part 2 of the series; applying variables to products is covered in the next (separate) video.

## Key takeaways
- Where: admin `MegaEdit variable` section; click `Add` (top left) to open `Create Variable Set`. Enter name and description.
- Set-level `context` dropdown (4 options):
  - `No session` (default): no session applied, set acts independently.
  - `Checkout session`: all items in the cart share the same session; once the basket is ordered the old session ends and a new one starts.
  - `Shopping cart group`: applies to all jobs with the same group ID; mainly used for the custom kit product.
  - `Permanent`: context applied all the time.
- Click `Save and continue`, then `Add new variable`; enter variable name and choose type from the `variable type` dropdown (text, image shown; also date/time/colour per the intro).
- Per-variable context (expand the variable; 3 options):
  - `Job level`: linked products do not share values; values are specific to that product only.
  - `Interlinked session` (default): the most recent value entered is available to all NEW jobs (existing jobs in the session do not inherit it).
  - `Session`: value is always shared across the same session.
- Constraints available per variable type: default values, min/max length, `regex` options, validations; for image variables e.g. allowed upload file type.
- Click `Create` to finish each variable.

## Related
[[what-are-megaedit-variables]] [[how-to-use-the-cross-sells-feature-alongside-megaedit-variables]]
