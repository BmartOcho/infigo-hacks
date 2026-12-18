---
title: "Group Master Behaviour in Invent | IV_Logic_003"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1271/group-master-behaviour-in-invent-iv_logic_003"
type: "tutorial"
date: "unknown"
tags: [invent, spread-behaviour, group-master, group, hide-fields, no-spread]
relevance: "high"
---

## Summary
Demonstrates the group master setting: one field in a group is designated master and drives the visibility of all the other (non-master) fields in that group.

## Key takeaways
- Configuration shown: one field set as **group master** plus spread behaviour set to **no spread**.
- Example group of four fields (1-4), field 2 is the master:
  - hiding field 1 or field 3 (non-masters) acts in isolation, as expected;
  - hiding field 2 (the master) has a knock-on effect: all other non-master fields in the group are hidden too.
- Use case: a static label field that should disappear whenever its value field (the master) is hidden.
- Set in the Invent panel group options (see [[configuring-spread-behaviour-in-invent]]).
- Step-by-step guide unavailable on the page; content from transcript.

## Related
[[what-is-spread-behaviour-in-invent]], [[configuring-spread-behaviour-in-invent]], [[horizontal-andor-vertical-spread-behaviour-in-invent]]
