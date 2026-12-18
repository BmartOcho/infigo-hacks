# MegaEdit Docs Library — Index

Documentation harvested from Infigo Academy on **MegaEdit** (Infigo's browser VDP editor) and adjacent pricing-script tutorials/references.

## Files

### MegaEdit core

| File | What it covers |
|------|----------------|
| [megaedit-overview.md](megaedit-overview.md) | Category index — full ME_001..ME_032 series, sub-categories under Editor Plugins MegaEdit (Basics, Core Components, Editor Tools, MegaEdit Topics, Photo Sources, Scripts, FAQ) |
| [megaedit-customer-page-deletion.md](megaedit-customer-page-deletion.md) | Customer page delete needs Product Properties Min Pages below the template page count; not a MEX or logic setting (LIVE 2026-12-03) |
| [megaedit-batch-csv-upload.md](megaedit-batch-csv-upload.md) | **ME_022 Batch data** — Two-switch setup (Batch source=CSVPlugin + Standard Batch Script), placeholder syntax `[++Name++]`, CSV upload mapping |
| [csv-image-swap-album-syntax.md](csv-image-swap-album-syntax.md) | **Hack note (May 2026)** — per-record image swap in batch: CSV cell `AlbumName/ImageName.ext` on an image field (extension required, contrary to Infigo docs). Covers the image half of the Variable-Logic-in-batch gap. |
| [megaedit-scripts-config.md](megaedit-scripts-config.md) | **ME_026 Scripts config** — Per-product vs Global config, custom vs hardcoded scripts |
| [megaedit-barcodes.md](megaedit-barcodes.md) | **ME_029 Barcodes** — Barcode Field script, types (QR/Data Matrix/GS1), Auto Scale, Human Readable, color |
| [megaedit-sync-inputs-to-attributes.md](megaedit-sync-inputs-to-attributes.md) | Product Attribute Sync Script — tag fields with `save to attribute_<name>` to push MegaEdit input values into Infigo product attributes on Add to Basket |
| [static-text-beside-csv-placeholder.md](static-text-beside-csv-placeholder.md) | **Hack (Nov 2026):** literal text in the same field as a `[#Column#]` placeholder prints on every record and can't be removed by the CSV; fix = new product with one free-text placeholder |
| [background-logo-drops-in-acrobat-unbalanced-form.md](background-logo-drops-in-acrobat-unbalanced-form.md) | **Hack:** logo missing from site PDF in Acrobat but fine in the browser = unbalanced q/Q or BDC/EMC in a background form (sliced .ai stream); rebalance and re-upload the .mex |

### Pricing scripts (MegaEdit-adjacent VDP/batch)

| File | What it covers |
|------|----------------|
| [pricing-script-overview-toolbox.md](pricing-script-overview-toolbox.md) | Conceptual overview — one CSV in Global Additional Data drives many products |
| [pricing-script-generic-basics.md](pricing-script-generic-basics.md) | **GT_PR_001 Basics** — Attach GenericPricingScript, upload CSV, override filePath, common syntax pitfalls (trailing comma) |
| [pricing-script-tiered.md](pricing-script-tiered.md) | **GT_PR_002 Tier pricing** — `useTierPrice: true`, quantity column, bracket selection logic, debug mode |
| [pricing-script-multipart-csv.md](pricing-script-multipart-csv.md) | **GT_PR_003 Multi-part CSVs** — Split large pricing tables for performance via `subDirectory`/`baseFileName`/`separator`/`splitMapping` |
| [pricing-script-interface-docs.md](pricing-script-interface-docs.md) | Pointer to @infigo-official/types-for-pricing-script (NPM + GitHub Pages) — authoritative API reference |
| [megaedit-pricing-script-item-properties.md](megaedit-pricing-script-item-properties.md) | **Item.\* batch/VDP API quick-ref** — IsBatch, NumberOfRecords, Quantity, BatchTiers, HelperMethods.FindTier; reminder: return UNIT price only on batch (our shop hack) |
| [megascripts-types-documentation.md](megascripts-types-documentation.md) | Pointer to @infigo-official/types-for-megascript (the in-editor MegaEdit scripting API, distinct from pricing scripts) |

### Academy harvest (2026-12-17)

One note per Infigo Academy article in the MegaEdit/Invent categories (inventory of all category pages; see master `INDEX.md` for gaps).

| File | What it covers |
|------|----------------|
| [about-chameleon.md](about-chameleon.md) | About Chameleon — one storefront, many brands; not a replacement for separate storefronts |
| [academy-webinar-april-2024-product-build-workshop-labels-in-megaedit.md](academy-webinar-april-2024-product-build-workshop-labels-in-megaedit.md) | Academy Webinar / April 2024 / Product Build Workshop - Labels in MegaEdit — thin webinar landing page, no settings |
| [adding-user-instructions-to-megaedit.md](adding-user-instructions-to-megaedit.md) | Adding user instructions to MegaEdit / ID:ME_025 — Catfish.Editor.InstructionPanel popup and loading screen hints |
| [adding-your-dieline-to-3d-blender-model.md](adding-your-dieline-to-3d-blender-model.md) | Adding your Dieline to 3D Blender Model / ME_3D_005 — material + Smart UV Project |
| [an-introduction-to-megaedit-3d.md](an-introduction-to-megaedit-3d.md) | An Introduction to MegaEdit 3D / ME_3D_001 — what 3D Preview is, canvas-to-mesh mapping |
| [an-overview-of-3d-preview-configuration.md](an-overview-of-3d-preview-configuration.md) | An overview of 3D Preview Configuration / ME_3D_003 — five-step build workflow |
| [an-overview-of-the-multipart-config-page.md](an-overview-of-the-multipart-config-page.md) | An Overview of the "MultiPart Config" page — product-level Multi-part config page tour |
| [backgrounds-in-megaedit.md](backgrounds-in-megaedit.md) | Backgrounds in MegaEdit / ID:ME_020 — Background categories live on the canvas; images stretch to canvas |
| [branding-the-megaedit-editor.md](branding-the-megaedit-editor.md) | Branding the MegaEdit editor / ID:ME_007 — Editor colour pickers and loading screen logo |
| [build-a-business-card-product-end-to-end.md](build-a-business-card-product-end-to-end.md) | Build a Business Card Product, End to End — full Invent-to-MegaEdit build |
| [build-an-event-programme-product-end-to-end.md](build-an-event-programme-product-end-to-end.md) | Build an Event Programme Product, End to End — multi-page Invent build |
| [change-your-storefront-appearance-based-on-customer-using-chameleon.md](change-your-storefront-appearance-based-on-customer-using-chameleon.md) | Change your storefront appearance based on customer using Chameleon / ID:BG_023 — enable Chameleon, groups, rule fields, context variants |
| [changing-barcode-types-for-vr-cards.md](changing-barcode-types-for-vr-cards.md) | Changing Barcode Types for VR Cards — Invent QR cannot be switched to another type in ME |
| [clipart-in-megaedit.md](clipart-in-megaedit.md) | Clipart in MegaEdit / ID:ME_011 — Clipart categories, per-product enablement, no interaction with image frames |
| [configuring-enhanced-album-management-for-your-storefronts.md](configuring-enhanced-album-management-for-your-storefronts.md) | Configuring Enhanced Album Management for your storefronts / AM_002 — Enhanced Latest, Hide Album tab, Layout Manager module |
| [configuring-image-fields-in-megaedit.md](configuring-image-fields-in-megaedit.md) | Configuring image fields in MegaEdit / ID:ME_008 — Image frame option tabs and Details restrictions |
| [configuring-product-versioning-in-the-editor.md](configuring-product-versioning-in-the-editor.md) | Configuring Product Versioning in the Editor — Normal / Copy design / Copy design and normal |
| [configuring-text-fields-in-megaedit.md](configuring-text-fields-in-megaedit.md) | Configuring text fields in MegaEdit / ID:ME_009 — Text frame options, font sets, Details tab, positional-issue check |
| [configuring-your-megaedit-product-for-3d-preview.md](configuring-your-megaedit-product-for-3d-preview.md) | Configuring your MegaEdit Product for 3D Preview / ME_3D_008 — front-end canvas setup and verification |
| [considering-minimum-and-maximum-order-limits-on-multipart-versioned-products.md](considering-minimum-and-maximum-order-limits-on-multipart-versioned-products.md) | Considering Minimum and Maximum Order Limits on Multipart Versioned Products — per-version min/max basket check setting |
| [create-a-basic-dynamic-letter-template.md](create-a-basic-dynamic-letter-template.md) | Create a basic dynamic letter template / ID:ME_010 (task) — Practice task checklist for a locked-down letter template |
| [create-an-upload-product-multi-part.md](create-an-upload-product-multi-part.md) | Create an upload product - Multi Part — MultiPartUploadMaxFileSizeBytes, Start button flow |
| [creating-a-megaedit-product.md](creating-a-megaedit-product.md) | Creating a MegaEdit product / ID:ME_001c — Two ways to create a MegaEdit product (direct or convert a Stock product) |
| [creating-multi-image-masks.md](creating-multi-image-masks.md) | Creating multi-image masks / ID:ME_015 — One clipart overlay masking several image fields |
| [creating-your-2d-dieline-or-template-for-megaedit-3d.md](creating-your-2d-dieline-or-template-for-megaedit-3d.md) | Creating your 2D dieline or template for MegaEdit 3D / ME_3D_004 — texture template vs output template |
| [custom-data-category.md](custom-data-category.md) | Custom Data Category — full admin guide, 10,000-record limit, add-only uploads |
| [enhanced-sharing-options-in-media-albums.md](enhanced-sharing-options-in-media-albums.md) | Enhanced Sharing Options in Media Albums / AM_004 — Can Explicitly Share; Not shared/General/Product/Category/Customer role/Departments |
| [error-investigation-in-megaedit.md](error-investigation-in-megaedit.md) | Error Investigation in MegaEdit / ME_032 — find failing field by ID via Menu > Error debugging |
| [examples-of-megaedit-3d.md](examples-of-megaedit-3d.md) | Examples of MegaEdit 3D / ME_3D_000 — example 3D products tour |
| [extra-artwork-verification-with-multipart-using-blocker-status-or-approval-workflow.md](extra-artwork-verification-with-multipart-using-blocker-status-or-approval-workflow.md) | Extra Artwork Verification with Multipart Using Blocker Status or Approval Workflow — storefront-wide manual checks |
| [fonts-in-megaedit.md](fonts-in-megaedit.md) | Fonts in MegaEdit / ID:ME_019 — Font upload, naming conventions, bold/italic linking, cache clearing |
| [further-customisation-of-your-storefront-with-chameleon.md](further-customisation-of-your-storefront-with-chameleon.md) | Further customisation of your storefront with Chameleon / ID:BG_024 — per-group logo, banner, category links, CSS, emails |
| [global-settings-localization-and-advanced-options-multipart-configuration.md](global-settings-localization-and-advanced-options-multipart-configuration.md) | Global Settings Localization and Advanced Options (MultiPart Configuration) — global config node, per-language UI text, Force page flip |
| [how-to-create-megaedit-variables.md](how-to-create-megaedit-variables.md) | How to Create MegaEdit Variables — variable sets, set contexts and per-variable contexts |
| [how-to-customise-helper-text-on-multipart-versioned-product-ui.md](how-to-customise-helper-text-on-multipart-versioned-product-ui.md) | How To Customise Helper Text On Multipart Versioned Product UI — Version Help Text tooltip and label language strings |
| [how-to-use-the-cross-sells-feature-alongside-megaedit-variables.md](how-to-use-the-cross-sells-feature-alongside-megaedit-variables.md) | How to use the Cross Sells feature alongside MegaEdit Variables — Dynamic Preview on Cross-cell, basket settings |
| [introduction-to-album-management-features.md](introduction-to-album-management-features.md) | Introduction to Album Management Features / AM_001 — enhanced albums overview |
| [layouts-in-megaedit.md](layouts-in-megaedit.md) | Layouts in MegaEdit / ID:ME_021 — Layout categories on canvas; layouts saved from the editor |
| [linking-2d-dieline-locations-to-the-3d-model-mesh-in-blender.md](linking-2d-dieline-locations-to-the-3d-model-mesh-in-blender.md) | Linking 2D Dieline Locations to the 3D Model Mesh in Blender / ME_3D_006 — position islands, Export THREE |
| [linking-your-3d-model-to-your-megaedit-product.md](linking-your-3d-model-to-your-megaedit-product.md) | Linking your 3D Model to your MegaEdit Product / ME_3D_007 — JSON edits, Preview Type = 3D Preview, config snippet |
| [managing-albums-and-sub-albums.md](managing-albums-and-sub-albums.md) | Managing Albums and Sub-Albums / AM_003 — create/manage albums; search is current-level only |
| [managing-the-megaedit-left-pane.md](managing-the-megaedit-left-pane.md) | Managing the MegaEdit left pane / ME_027b — Hide Left Pane setting (admin/editor/Invent) plus legacy tab toggles |
| [masks-in-megaedit.md](masks-in-megaedit.md) | Masks in MegaEdit / ID:ME_013 — Mask categories; black background, white shape files |
| [megaedit-canvas.md](megaedit-canvas.md) | MegaEdit Canvas / ID:ME_002 — Fixed, dynamic (min/max/step) and multi-size canvases with price factors |
| [megaedit-output-type.md](megaedit-output-type.md) | MegaEdit Output Type / ID:ME_004 — All output type settings: bleed, covers, gutter, spine tiers, margins, factors |
| [megaedit-problem-solvers-canvas-layouts-and-output.md](megaedit-problem-solvers-canvas-layouts-and-output.md) | MegaEdit Problem Solvers: Canvas, Layouts & Output — dynamic canvas, output type/spine, rotation MegaScript |
| [megaedit-problem-solvers-editor-appearance-product-page-and-pricing.md](megaedit-problem-solvers-editor-appearance-product-page-and-pricing.md) | MegaEdit Problem Solvers: Editor Appearance, Product Page & Pricing — Upload UI, CATFISH_ME_ attributes, canvas-area pricing, spell check |
| [megaedit-problem-solvers-getting-started-and-editor-how-tos.md](megaedit-problem-solvers-getting-started-and-editor-how-tos.md) | MegaEdit Problem Solvers: Getting Started & Editor How-Tos — editor basics, categories, fonts, text styles, FAQs |
| [megaedit-problem-solvers-megascripts-form-builder-and-data.md](megaedit-problem-solvers-megascripts-form-builder-and-data.md) | MegaEdit Problem Solvers: MegaScripts, Form Builder & Data — script configs, tags, Fit Width by Tracking, Custom Data limits |
| [megaedit-product-properties.md](megaedit-product-properties.md) | MegaEdit Product Properties / ID:ME_005 — Min/max pages, price per page, Ignore MegaEdit pricing flag, batch source, page splits |
| [megaedit-stock.md](megaedit-stock.md) | MegaEdit Stock / ID:ME_003 — Stock fields (MicronThickness, Weight, Color, texture) and assignment |
| [modify-the-aesthetics-of-your-megaedit-workspace.md](modify-the-aesthetics-of-your-megaedit-workspace.md) | Modify the Aesthetics of your MegaEdit Workspace / ME_030 — solid background, transparent page border, cosmetic cover shape |
| [multipart-problem-solvers.md](multipart-problem-solvers.md) | Multipart Problem Solvers — many multipart how-tos incl. XML snippets |
| [multipart-providing-customers-with-upload-requirements-and-sample-download-files.md](multipart-providing-customers-with-upload-requirements-and-sample-download-files.md) | (MultiPart) Providing Customers with Upload Requirements and Sample Download Files — instructions and sample file on upload screen |
| [page-split-settings.md](page-split-settings.md) | Page split settings — split output into cover/content parts, page range syntax |
| [placeholders-in-megaedit.md](placeholders-in-megaedit.md) | Placeholders in MegaEdit / ID:ME_014 — Placeholder image categories (one per product) and forced placeholder image |
| [product-prep-work.md](product-prep-work.md) | Product prep work / ID:ME_001B — A MegaEdit product needs Stock, Canvas and Output Type or it shows issues and will not load |
| [setting-default-megaedit-product-settings.md](setting-default-megaedit-product-settings.md) | Setting default MegaEdit product settings / ME_028 — per-product Product Options vs global Default Product Configuration (new products only) |
| [setting-up-chameleon-and-managing-access.md](setting-up-chameleon-and-managing-access.md) | Setting up Chameleon and managing access — Help Desk reference, 15-group limit, all rule fields |
| [setting-up-custom-data-on-an-infigo-product.md](setting-up-custom-data-on-an-infigo-product.md) | Setting up Custom Data on an Infigo Product — Custom Data Category on legacy Infigo Editor products |
| [spot-colours-in-megaedit.md](spot-colours-in-megaedit.md) | Spot colours in MegaEdit / ID:ME_016 — Predefined named spot colours in pickers |
| [static-part-specification-multipart-configuration.md](static-part-specification-multipart-configuration.md) | Static Part Specification (MultiPart Configuration) — append static PDF at start/end; use static PDF config ID |
| [stock-creation-and-settings-megaedit.md](stock-creation-and-settings-megaedit.md) | Stock Creation and Settings - MegaEdit — Stock item fields |
| [subscript-and-superscript-support-in-megaedit-and-invent.md](subscript-and-superscript-support-in-megaedit-and-invent.md) | Subscript and Superscript Support in MegaEdit and Invent — native sub/superscript buttons, Fit to Box, InDesign retention |
| [switching-to-the-updated-multipart-ui-for-older-storefronts.md](switching-to-the-updated-multipart-ui-for-older-storefronts.md) | Switching to the Updated MultiPart UI (For Older Storefronts) — Use New Multipart Editor UI toggle |
| [the-basic-structure-of-multipart-configuration-xml.md](the-basic-structure-of-multipart-configuration-xml.md) | The Basic Structure of MultiPart Configuration XML — the three XML blocks |
| [upload-folders.md](upload-folders.md) | Upload folders — Configuration > Resources > Upload Folders fields |
| [upload-part-specification-multipart-configuration.md](upload-part-specification-multipart-configuration.md) | Upload Part Specification (MultiPart Configuration) — part fields, upload count, PitStop profiles, max upload size setting |
| [using-megaedit-batch-mode-to-update-barcodes.md](using-megaedit-batch-mode-to-update-barcodes.md) | Using MegaEdit Batch Mode to Update Barcodes / ME_029 — CSV drives barcode content |
| [what-are-megaedit-variables.md](what-are-megaedit-variables.md) | What are MegaEdit Variables? — link a field across unlimited products |
| [what-are-multipart-products-with-examples.md](what-are-multipart-products-with-examples.md) | What are MultiPart Products? (With Examples) — overview of upload, versions, merge, 3D preview |
| [what-you-will-need-to-configure-megaedit-3d.md](what-you-will-need-to-configure-megaedit-3d.md) | What you will need to configure MegaEdit 3D / ME_3D_002 — separate licence, Blender 2.79, THREE add-on |

## Notes / gaps

- ~~GitHub Pages type-defs sites~~ — resolved 2026-12-17: see `05-community/types-for-megaedit-api.md`, `types-for-megascript-api.md`, `types-for-pricing-scripts-api.md`.
- **Zendesk MegaEdit articles** (https://infigosoftware.zendesk.com/hc/en-us/categories/200325159-MegaEdit) returned empty (JS-rendered SPA). Same content is generally available on academy.infigo.net.
- Several ME_NNN videos exist on Infigo's YouTube embeds inside the academy pages but were not separately harvested — see overview file for the full list of ME_001..ME_032 academy page URLs.
- Older Tutorial pages (e.g. iframe, 3D Preview Module, Form Builder, Upload UI, MegaEdit Variables, Invent, Connect: Switch) live under MegaEdit category but are out of scope here.
