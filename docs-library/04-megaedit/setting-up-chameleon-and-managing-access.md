---
title: "Setting up Chameleon and managing access"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1496/setting-up-chameleon-and-managing-access"
type: "article"
date: "2024-01-29"
tags: [chameleon, chameleon-groups, context-variants, editable-content, css-override, message-templates, access]
relevance: "medium"
---

## Summary
Help Desk reference for enabling Chameleon, creating groups and rules, and adding Context Variants. Text equivalent of BG_023; it states a higher group limit than the video.

## Key takeaways
- Paid module; raise a support ticket for user access, then `Configuration > Settings > General Settings` > `Enable Chameleon` > Save (top right).
- Groups at `Content Management > Chameleon` > `Add New Chameleon Group`: name, tick enable, `Insert`. `+` expands, `Edit` renames or enables/disables.
- Limit: **up to 15 groups** (the Academy video BG_023 says 10). Too many = harder to manage and slower site.
- Rules: expand group > `Add New Chameleon Configuration` > name/enable/`Insert` > `Configuration` > set fields > Save (top right). All configured fields must pass; any one passing rule puts the user in the group. Most-matching-rules wins; ties are invalid.
- Fields: `Enabled`, `Order` (lower = earlier in admin list), `UrlPattern` (regex vs current URL path), `Department`, `Customer role`, `Category` (currently browsing), `Product group` (on product landing page), `Product tag` (on product landing page), `Valid from` (start date, met once not in future), `Valid to` (end date, met until passed).
- Context Variants for `CSS Override`, `Editable Content`, `Message Templates`: Edit the item, click `+`, pick group, `Create`; new tab shows a copy of the original, with an `X` to remove. If groups lack variants, `+` shows as the last tab. Example block name `HTMLContentBlock1`; Ctrl+F finds blocks on the long page.

## Related
[[change-your-storefront-appearance-based-on-customer-using-chameleon]], [[further-customisation-of-your-storefront-with-chameleon]], [[about-chameleon]]
