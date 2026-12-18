---
title: "Managing the MegaEdit left pane | ME_027b"
source: "infigo-academy"
url: "https://academy.infigo.net/p/512/managing-the-megaedit-left-pane-me_027b"
type: "article"
date: "2023-08-31"
tags: [megaedit, left-pane, hide-left-pane, product-options, tab-display-order, show-only-for-admins, invent, mex]
relevance: "high"
---

## Summary
Documents the `Hide Left Pane` setting (new method) and the legacy method of hiding individual left-pane tabs through Product Options. Explains what decides which tabs end users see, including the admin-only resource flag, and how the setting travels in an Invent `.mex` package.

## Key takeaways
- `Hide Left Pane`: hides the whole design-tool sidebar for distraction-free or kiosk-style products. Default `false`. For right-to-left storefronts the panel is on the right but the same toggle applies.
- Three places to set it:
  - Admin: `MegaEdit Product Settings > Default Product Configuration` tab > `Left Pane` section > `Hide Left Pane`. Becomes default for products created after the change; does not alter products already saved as Default.
  - Editor: `Menu > Product Options > Hide Left Pane`; applies to that product only, saved inside the product file, carried over on duplicate. Refresh the editor to apply.
  - Invent (InDesign): `Setup` tab > `Editor` > `Hide Left Pane`; packed into the `.mex` and respected on import into Admin.
- Legacy method (still valid if `Hide Left Pane` is off): `Menu > Product Options`, `Left Pane` section: `Show Layout Tab`, `Show Gallery Tab`; `Styling Features` section: `Toggle Tools Tab`, `Toggle Fields Tab`, `Toggle Pages Tab`. Save.
- Tab order setting: `tabname:position` pairs comma separated, e.g. `layout:1,pages:2,background:3`.
- Tabs visible depend on: customer role, MegaEdit product settings, and resource view rights. Tabs such as Clipart, Backgrounds, Layouts only appear if the product has those resources.
- Gotcha: admins ALWAYS see the left pane and resource tabs, even in `Emulate User Mode`; only logging in as a non-admin gives the true view.
- Resource flag `Show only for admins` (e.g. Clipart Categories): true hides the resource and its tab from general users; false shows it.
- If all tabs are disabled/admin-only the pane is hidden entirely for end users.
- Invent products built with a form can still switch admin-only resources via the preconfigured form linked to an Invent resource set.

## Related
[[megaedit-canvas]], [[clipart-in-megaedit]], [[layouts-in-megaedit]], [[backgrounds-in-megaedit]], [[invent-setup-tab]], [[mex-file-format-anatomy]]
