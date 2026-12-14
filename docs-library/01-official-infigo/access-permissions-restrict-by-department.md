---
title: "Restricting Storefront visibility through Departments and Access Control (Access Permissions)"
source: "infigo-zendesk"
url: "https://infigosoftware.zendesk.com/hc/en-us/articles/200872888"
type: "article"
date: "2023-09-20"
harvested: "2026-12-14"
tags: [access-permissions, acl, departments, customer-roles, categories, products, visibility, storefront]
relevance: "high"
status: "not yet tested on our storefront"
---

## Summary
Infigo can show a category (and the products in it) only to chosen customers. Access Permissions check the customer's **Role** or **Department**. Almost every storefront customer has the same role (Registered), so Infigo recommends gating by **Department**. The feature is **off by default** for each storefront.

## Setup steps (from the article)
1. **Create the department:** Admin > **Configuration > Departments** > Add new record. Name is the field that matters; description, cost code and PL code are optional.
2. **Assign customers:** expand the department with **+** and tick each customer > **Save Changes**. You can also bulk-assign through the customer CSV import (the department must exist first; see [[customer-csv-bulk-import]]).
3. **Turn the feature on:** **Configuration > Settings > Access Permission Settings**:
   - **Access Permission Enabled** = on.
   - **Default Is Allowed**: True = customers in no department see **all** categories. False = all categories are hidden until a department is granted them. **Best practice is False**, then grant each department only what it needs.
   - **Include Children in Category Access**: also checks subcategories and the products in a category when deciding access.
   - **Deny Guest Accounts**: always tick True.
4. **Grant access:** **Catalogue > Access Permission > Setup Access Permissions**. The top of the page repeats the settings above. Pick the Role or Department, then a **target** area (Categories or Products cover normal site use) > **Load**. Tick an item to apply a rule to it, then grant access. An item left unticked stays restricted. **Save** the mappings.
5. **Verify:** impersonate a customer in the department, or use the **Access Permissions test** in the same menu.

## Worked example (from the article)
Department A should see Category A only, not Category B:
- Default Is Allowed = **False**.
- Add one rule: Department A → Category A. This includes the products in Category A.
- Result: Department A sees only Category A. Category B is hidden from them because nothing grants it.

## Caveats / open questions (check when testing)
- **Turning on Default Is Allowed = False hides every category from every customer who isn't granted access.** On a live storefront, plan the grants before you flip it, or test on a staging storefront first.
- **Content pages (topics, or pages built with the Sep-2026 drag-and-drop page builder) are not mentioned.** The article only names Categories and Products as targets. The target dropdown may list more options, so check it when testing. If content pages aren't there, ask Infigo Support or link the page only from a restricted category.
- A direct URL to a restricted category or product: not confirmed whether it is blocked or only hidden from menus. Test it by impersonating a customer and pasting the URL.
- **Fallback:** a **separate storefront** that only the customer group can log into cuts them off from everything else completely, at the cost of more setup.
- The article dates from 2023 (Zendesk). The admin menu paths may have moved since.

## Related
[[customer-csv-bulk-import]] · [[department-specific-pricing]] · [[pricing-visibility-control]]
