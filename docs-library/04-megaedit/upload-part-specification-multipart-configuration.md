---
title: "Upload Part Specification (MultiPart Configuration)"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2220/upload-part-specification-multipart-configuration"
type: "tutorial"
date: "unknown"
tags: [multipart, configuration-xml, upload-part, pitstop-profile, check-profile, fix-profile, upload-size]
relevance: "high"
---

## Summary
Walkthrough of defining an "upload" part in the multipart configuration (name, type, page range, check/fix profiles, UI text, upload count) and how PitStop profiles plug in.

## Key takeaways
- Part fields: name; `type` (uploadable part, or static product - see [[static-part-specification-multipart-configuration]]); page number range; check and fix profiles; `UI name`; `UI description`; upload count.
- Upload count type: range (min/max, e.g. min 1 max 1 for a single cover upload) or "at least one" (customer chooses how many upload areas; all are combined into the same part/PDF).
- In the resulting XML: `PartConfiguration type="userupload"` with name, min/max pages and `requiredCheckProfile` / `optionalFixProfile`; `InputItems` with names; `Order`.
- PitStop profiles (external, `.ppp` files): imported at admin area > `PDF Profile Setup`.
  - Check profile: preflight and report only, no file change.
  - Fix profile: auto-fixes the upload.
  - Output PDF profile: runs on the merged output; set on the `Multi-part config` page, not in the XML.
  - Check and fix are set in the XML (or the builder tool) by profile name. Think "step one / step two": a fix-only setup puts the profile name in the fix field only; use both when you want both.
- Upload size: Infigo Settings, search multipart: `MultiPart upload Max file size in bytes`. Default low (about 5 MB, per the speaker). Storefront-wide.
- To apply: paste the generated XML into the product's config box, then refresh the product and restart the upload flow.

## Related
- [[the-basic-structure-of-multipart-configuration-xml]]
- [[global-settings-localization-and-advanced-options-multipart-configuration]]
- [[multipart-problem-solvers]]
