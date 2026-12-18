---
title: "Setting up basic variable logic in Invent | IV_010"
source: "infigo-academy"
url: "https://academy.infigo.net/p/333/setting-up-basic-variable-logic-in-invent-iv_010"
type: "tutorial"
date: "2022-12-15"
tags: [invent, variable-logic, rules, conditions, actions, set-value, show-hide]
relevance: "high"
---

## Summary
Introduces Invent variable logic: rules made of conditions and actions, with if / else if / else branching. The example switches the logo when the background colour changes.

## Key takeaways
- `Variables` > `Setup Logic` > `Add Logic`. A rule needs a name (description optional).
- Limits per rule: maximum 10 Conditions and maximum 50 Actions.
- Structure: at least one `if` statement; any number of `else if` statements (checked in order, first true wins); optional final `else` catch-all with an Action only (no Condition). Order matters.
- Condition target: `Always`, `Never`, or a variable. Multiple conditions per statement can require ALL, some, or just one to be met. Operators include contains, does not contain, equals, etc., against a value. Example: `Logo Side Background | Equals | Navy` (Variable | Status | Variable Option).
- Actions apply to Variables and Fields; three types: `Set Value`, `Show`, `Hide`.
- Example setup: Color Set + two-logo Image Set; one dropdown for colour (on form), one for logo (not on form); logic sets logo based on background colour.
- Workflow: Save, export MEX, import, launch; changing the colour variable updates the logo through the logic.

## Related
[[invent-variable-logic]] [[logic-rules-json-schema]] [[variable-logic-batch-ceiling]] [[create-an-adjustable-business-card-design]] [[boolean-variables]]
