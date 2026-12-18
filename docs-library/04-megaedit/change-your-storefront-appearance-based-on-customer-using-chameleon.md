---
title: "Change your storefront appearance based on customer using Chameleon | ID:BG_023"
source: "infigo-academy"
url: "https://academy.infigo.net/p/296/change-your-storefront-appearance-based-on-customer-using-chameleon-idbg_023"
type: "tutorial"
date: "2022-09-26"
tags: [chameleon, storefront-look-and-feel, chameleon-groups, context-variants, editable-content, css-override, message-templates, impersonate]
relevance: "medium"
---

## Summary
Introduces the paid Chameleon module, which serves different versions of Message Templates, Editable Content and CSS Override to different users of the same storefront. Walks through enabling the module, creating Chameleon Groups and rules, and adding Context Variants to an Editable Content block. Storefront-admin feature; nothing lives in a MEX template.

## Key takeaways
- Chameleon changes look and feel only. It does NOT control which products a customer can see (that is Access Permissions); the two are designed to be paired.
- Chameleon is a **paid module**. A support ticket is needed so Infigo enables user access to it.
- Enable: `Configuration > Settings > General Settings` > tick `Enable Chameleon` > Save.
- Manage groups: `Content Management > Chameleon` > `Add New Chameleon Group` > name, `Enabled`, `Insert`.
- Group limit stated in this video/guide: up to 10 groups (the Help Desk article [[setting-up-chameleon-and-managing-access]] says 15 - treat 15 as current). Many groups are harder to manage and can slow the site.
- Rules: expand a group with the `+` icon > `Add New Chameleon Configuration` > name, `Enabled`, `Insert`, then `Configuration` to set fields. Rule fields: `Enabled`, `Order`, `UrlPattern` (regex on URL path), `Department`, `Customer role`, `Category`, `Product group`, `Product tag`, `Valid from`, `Valid to`.
- A rule passes only if EVERY configured field passes (e.g. Department + Customer role = must satisfy both). A user is in a group if they meet all conditions of ANY one of that group's rules.
- If a user matches rules of several groups they land in the group with the most matching rules; a tie is an invalid configuration, so make rules unique.
- Context Variant = a group's version of an editable item. Areas supported: `CSS Override`, `Editable Content`, `Message Templates`.
- Create a variant: `Content Management > Editable Content` > Edit a block (e.g. homepage banner) > click `+` > pick the group > `Create` > edit the new tab. The default `Editable Content` tab is what users outside every group see.
- Tip: switch the body editor to `Code Mirror Editor`, copy the default tab's HTML into the group tab, then edit only the differences. Click `Save and Continue Edit` after each tab or changes are lost. Untick `Apply Default Styling` where used.
- Test: `Customers > Customer Management > Public store` / `Impersonate`. Admin accounts outside any department see the default tab.

## Related
[[further-customisation-of-your-storefront-with-chameleon]], [[setting-up-chameleon-and-managing-access]], [[about-chameleon]]
