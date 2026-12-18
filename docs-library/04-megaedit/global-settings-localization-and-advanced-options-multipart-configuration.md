---
title: "Global Settings Localization and Advanced Options (MultiPart Configuration)"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2222/global-settings-localization-and-advanced-options-multipart-configuration"
type: "tutorial"
date: "unknown"
tags: [multipart, configuration-xml, localization, flipbook-preview, 3d-preview, mandatory-preview]
relevance: "high"
---

## Summary
Covers configuration-node global settings of the multipart XML, per-language UI text, and advanced preview options (flipbook, 3D).

## Key takeaways
- Global settings live in the `Configuration` node and apply to the whole product: preview type, whether preview is mandatory, whether the customer must go through the upload editor or can add straight to basket and supply artwork later. Mostly true/false or omitted from XML.
- Localization: adding a language (e.g. French) in the builder gives each part's `UI name` and `UI description` a localized variant string.
- Advanced options: 3D preview needs many fields and usually Infigo team guidance.
- Flipbook preview: use standard preview type and set `Force page flip` true (builder option; forces flip-book mode).
- Related attributes seen elsewhere in Academy: `previewModeType`, `editorMode`, `confirmPreview` (see [[multipart-problem-solvers]]).

## Related
- [[upload-part-specification-multipart-configuration]]
- [[the-basic-structure-of-multipart-configuration-xml]]
