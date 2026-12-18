---
title: "🚀 Multipart Problem Solvers 🚀"
source: "infigo-academy"
url: "https://academy.infigo.net/p/3351/-multipart-problem-solvers-"
type: "article"
date: "unknown"
tags: [multipart, problem-solvers, multipart-config, pitstop-profile, versioned-products, preflight, allowed-mime-types, preview-page-box]
relevance: "high"
---

## Summary
Collection of multipart how-tos: downloading auto-fixed PDFs, allowing extra asset file types, choosing the PDF page box for previews, editable quantities and artwork previews for versions, Version Attributes, and blocking ordering when preflight fails.

## Key takeaways
- Download fixed PDF: product `Multi Part config` > checkbox `Allow download of corrected files`. Needs a fix PitStop profile attached. After fix, the file gets suffix `_{FixProfileName}.pdf` and a Download button shows on the upload success screen; multiple files can be merged into one download.
- Extra file types (XML schema from April 2025, new multipart UI):
  - `<PartConfiguration type="asset" mode="asset" name="..."/>` marks a fixed artwork upload.
  - `<AllowedMimeTypes>` (optional): comma-separated extensions and/or MIME strings. Omitted = storefront default (PDF + globally enabled images).
  - `<Usage type="range" min max/>` sets upload count.
  - Asset parts never preview: keep `previewModeType="normal"` and `confirmPreview="False"`.
  - Test: listed types accepted, unlisted (e.g. DOCX) blocked, no preview step on Add to Basket.
- Preview page box: attribute `previewPageBoxOption` on `Configuration` XML. Values `TrimBox`, `CropBox`, `BleedBox`, `ArtBox`, `MediaBox` (default and fallback for backward compatibility).
- Editable quantity for versions: Basket Settings > `Allow quantity editing for versions`; optionally also `Consider versions on min/max quantity checks` (see [[considering-minimum-and-maximum-order-limits-on-multipart-versioned-products]]).
- Artwork previews for versions on product page, cart and job tickets: in MultiPart XML Config change `PartConfiguration` type from `asset` to `userupload` (update mode accordingly).
- Version Attributes: product attributes whose name starts with `Version_` (case-insensitive), text box or multiline text box, added under Product Variant. Product page/basket switch to a "multi-design" layout; items with identical Version Attribute values never merge into one line.
- Block ordering on failed preflight:
  - Setting `Block Multipart Ordering On Failed Preflight` in Admin > Configuration > Settings > Product and Editor Settings > Infigo Settings > Main tab > Multipart Products > Multipart Upload. On by default; covers all multipart upload products.
  - Needs `Use New Multipart Editor UI` on (switching it changes every multipart product's editor and admin screens).
  - Part must have a check profile (`Default check profile` on `Multi Part config`, or part-level); a part with no profile is never blocked.
  - PDF profile `Reporting` (Configuration > Resources > PDF Profile Setup, not PDF Profile Settings) must be `Pdf` or `PdfAndXml`; `No` never blocks.
  - Warnings alone never block. Customer sees red message, `Validation Failed` panel with `Download report`, disabled `Preview & Add to Basket`; removing the file and uploading a valid one re-enables it. Edited basket items with a failed file cannot be checked out.
- A "Multipart Product Config Builder" tool (beta) exists on the Academy.

## Code / config snippets
Asset part with allowed types (verbatim structure from the page):
```xml
<Configuration previewModeType="normal" confirmPreview="False">
  <Parts>
    <PartConfiguration type="asset" mode="asset" name="upload"/>
  </Parts>
  <InputItems>
    <InputItem type="part">
      <ItemInfo>
        <InternalName>upload</InternalName>
        <UIName>Upload your artwork</UIName>
        <UIDescription>Accepts PDF, AI, PSD, EPS, JPG or PNG.</UIDescription>
      </ItemInfo>
      <ItemContent>
        <PartName>upload</PartName>
        <Usage type="range" min="1" max="10"/>
        <AllowedMimeTypes>.psd,*.pdf,application/pdf,.jpg,.png,image/jpeg,image/png,.ai,application/postscript,.eps</AllowedMimeTypes>
      </ItemContent>
    </InputItem>
  </InputItems>
  <Order><OrderItem>upload</OrderItem></Order>
</Configuration>
```
Preview page box:
```xml
<Configuration previewPageBoxOption="TrimBox" previewModeType="minimumdummypages" editorMode="required" confirmPreview="False">
  <Parts><PartConfiguration type="userupload" name="upload" requiredCheckProfile="" optionalFixProfile="" /></Parts>
  ...
</Configuration>
```

## Related
- [[upload-part-specification-multipart-configuration]]
- [[the-basic-structure-of-multipart-configuration-xml]]
- [[how-to-customise-helper-text-on-multipart-versioned-product-ui]]
- [[switching-to-the-updated-multipart-ui-for-older-storefronts]]
