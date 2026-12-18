---
title: "Parent Variables in Invent | IV_Logic_008"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1276/parent-variables-in-invent-iv_logic_008"
type: "tutorial"
date: "unknown"
tags: [invent, parent-variable, child-variable, form, conditional-visibility, dropdown, boolean]
relevance: "high"
---

## Summary
Shows parent variables: a child form variable's visibility is tied to the value of another (parent) variable. It only affects the form, not the product canvas. A lighter-weight alternative to Invent Logic if-statements for form visibility.

## Key takeaways
- Lives in the Invent panel **Variables** tab: open the child variable, and at the top of its settings is a **parent** section.
- Steps: enable the parent variable option, select the variable that should control it, then specify the condition under which the child is visible.
- Boolean parent: condition is "parent is true" or "parent is false".
- Not limited to booleans: can be tied to a dropdown list, with the child visible only when a specific value is selected.
- Behaviour shown: parent enabled makes child visible and selectable; parent disabled hides it.
- Affects the user-facing form only; does not change anything on the product canvas (use [[what-is-invent-logic]] actions for that).
- Variable names are arbitrary (the demo just used "parent"/"child").

## Related
[[what-is-invent-logic]], [[invent-logic-field-actions-show-hide]], [[invent-variable-logic]]
