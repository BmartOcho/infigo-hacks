---
title: "The Basic Structure of MultiPart Configuration XML"
source: "infigo-academy"
url: "https://academy.infigo.net/p/2219/the-basic-structure-of-multipart-configuration-xml"
type: "tutorial"
date: "unknown"
tags: [multipart, multipart-config, configuration-xml, parts, input-items, order]
relevance: "high"
---

## Summary
Explains the three main sections of the multipart configuration XML so the config is less intimidating, and mentions an Academy config-builder tool that generates it.

## Key takeaways
- Config has three main blocks:
  1. Parts (`Parts` > `PartConfiguration`): the logical pieces of the output (e.g. front cover, internal content, back cover) and their specification.
  2. Input items (`InputItems`): per-part upload areas - allowed page counts, names and descriptions shown to the customer.
  3. Order (`Order`): sequence in which parts appear on the upload screen and are combined into the single output PDF. Wrong order gives a useless output.
- The video demonstrates a separate Academy "specification tool" page that builds the XML (later Academy text calls it the Multipart Product Config Builder, in beta).
- The XML is pasted into the `Multi-part config` page of a product (see [[an-overview-of-the-multipart-config-page]]).

## Related
- [[upload-part-specification-multipart-configuration]]
- [[static-part-specification-multipart-configuration]]
- [[global-settings-localization-and-advanced-options-multipart-configuration]]
- [[multipart-problem-solvers]]
