# Invent Docs Library — Index

Documentation harvested from Infigo Academy on **Invent** — the Adobe InDesign plugin that exports `.MEX` packages for MegaEdit. Covers install, the Setup tab, Variable Logic (the conditional rules engine that lives inside Invent and ships baked into the MEX), exporting, and troubleshooting.

## Files

| File | What it covers |
|------|----------------|
| [invent-overview.md](invent-overview.md) | Category index — Invent pathway (Getting Started → MegaEdit↔Invent → Resources → Variables → Forms → Exporting → FAQ), what Invent is, handoff model (Invent → MEX → MegaEdit) |
| [invent-install.md](invent-install.md) | **Getting Started** — Download Invent plugin + Anastasiy/AEScripts Extension Manager, install via Extension Manager, enable in InDesign via Window → Extensions → Infigo Invent |
| [invent-setup-tab.md](invent-setup-tab.md) | **Setup tab** (5 sub-tabs: Editor / Field / Image / Visual / Other) — MegaEdit product settings baked into the MEX. **Doc is stale**: real plugin also exposes Scripts, Hardcoded Scripts, Export Type, Page Type fields the Academy doc never mentions. |
| [invent-variable-logic.md](invent-variable-logic.md) | **Variable Logic** — Rules = Conditions + Actions (Set Value / Show / Hide), if / else if / else; works on Invent Variables and Fields. **Form-driven only — does not fire on CSV batch upload** (load-bearing limitation, see hack file). |
| [invent-export-package.md](invent-export-package.md) | **Exporting** — Save InDesign file → Export tab → Set Export File → Export. Validation errors block export. |
| [invent-mex-export-troubleshoot.md](invent-mex-export-troubleshoot.md) | **FAQ** — Common export failure: exporting to OneDrive / Dropbox / cloud-synced folder silently fails. Fix = export to a purely local path. |
| [invent-faqs.md](invent-faqs.md) | **FAQ** — Master Pages (static only), rectangle frames only, no Adobe Cloud Fonts, log file locations, version check, batch coming-later note. Comment thread confirms batch + Invent integration is a known gap. |
| [logic-rules-json-schema.md](logic-rules-json-schema.md) | **Hack note** — Variable Logic ships as plain `logicRules[]` JSON inside the MEX (no XML/script counterpart). Full schema of a 47-branch SetValue lookup rule; ids not labels; generatable by mexgen (Phase 6). |
| [variable-logic-batch-ceiling.md](variable-logic-batch-ceiling.md) | **Hack note (May 2026)** — why Variable Logic can't run per record in CSV batch: logic evaluates once on record 1; record switches only rewrite text; previews render server-side, so editor-script field changes never arrive. 9 probes, workarounds, side findings. |
| [invent-centrally-managed-dropdowns.md](invent-centrally-managed-dropdowns.md) | **Resources (Mar 2026)** — Text Library **External Data Source = Custom Data** (Category Id / Key Field / Value Field): dropdown options come from Admin → Custom Data at load time, so no re-export is needed when data changes. Fails silently back to static. Open questions for multi-location templates: reorder value, several values per key, batch, MEX shape. |
| [invent-image-variable-clipart-set-resolution.md](invent-image-variable-clipart-set-resolution.md) | **Hack note (live import test, Nov 2026)** — image-variable clipart set IDs that aren't embedded in the MEX are silently dropped on import; picker falls back to `<Product> Standard` clipart + media albums. Admin-owned media album shared by **Product** scope (storefront `/customer/albums` > Sharing Settings) shows to every customer of that product. `hideFromUsers` hides the clipart panel, not the picker. Deleting a catalog product orphans its MegaEdit product. |

### Academy harvest (2026-12-17)

One note per Infigo Academy article in the MegaEdit/Invent categories (inventory of all category pages; see master `INDEX.md` for gaps).

| File | What it covers |
|------|----------------|
| [barcodes-and-other-aidc-like-qr-in-invent.md](barcodes-and-other-aidc-like-qr-in-invent.md) | Barcodes (and other AIDC, like QR) in Invent / IV_025 — barcode field type, QR Advanced Text/Email/Business Card |
| [batch-mode-in-invent.md](batch-mode-in-invent.md) | Batch mode in Invent / IV_021 — Operation Mode Batch settings, Controlled by batch source, image refs |
| [boolean-variables.md](boolean-variables.md) | Boolean Variables / IV_013 — Enable Parent Variable show/hide |
| [building-a-form-in-invent-for-use-in-megaedit.md](building-a-form-in-invent-for-use-in-megaedit.md) | Building a form in Invent for use in MegaEdit / IV_009 — Single/Per Page form, popup variants, nested groups |
| [configuring-advanced-grouping-in-infigo-invent-for-indesign.md](configuring-advanced-grouping-in-infigo-invent-for-indesign.md) | Configuring Advanced Grouping in Infigo Invent for InDesign / IV_027 — boundary field, Self/Value/Auto/Content |
| [configuring-business-card-address-formatting.md](configuring-business-card-address-formatting.md) | Configuring Business Card Address Formatting — two-line address in one dropdown |
| [configuring-dropdown-addresses-on-business-card-templates.md](configuring-dropdown-addresses-on-business-card-templates.md) | Configuring Dropdown Addresses on Business Card Templates — address dropdown via text resource |
| [configuring-image-variables-to-accept-clipart-uploaded-images-or-both-in-invent.md](configuring-image-variables-to-accept-clipart-uploaded-images-or-both-in-invent.md) | Configuring image variables to accept clipart, uploaded images or both in Invent / IV_024 — Allow* options on image variables |
| [configuring-spread-behaviour-in-invent.md](configuring-spread-behaviour-in-invent.md) | Configuring Spread Behaviour in Invent / IV_Logic_002 — Enable fields, then group, then options |
| [configuring-text-inputs.md](configuring-text-inputs.md) | Configuring text inputs / IV_007 — Single/Multi/Rich Text modes, prepopulation, validation |
| [create-an-adjustable-business-card-design.md](create-an-adjustable-business-card-design.md) | Create an adjustable business card design / IV_008_TASK — practice task combining resource sets, variables, logic |
| [creating-a-megaedit-product-with-invent-template.md](creating-a-megaedit-product-with-invent-template.md) | Creating a MegaEdit product with Invent template / IV_002 — export MEX, convert stock product, MEX import auto-creates resources |
| [creating-and-utilising-a-colour-set-resource-set.md](creating-and-utilising-a-colour-set-resource-set.md) | Creating and utilising a Colour Set resource set / IV_006 — Color variable linked to field Background Type |
| [creating-and-utilising-background-resources.md](creating-and-utilising-background-resources.md) | Creating and utilising background resources / IV_003 — Background Set colours/images, Background Selection panel |
| [creating-simple-if-statements-in-invent.md](creating-simple-if-statements-in-invent.md) | Creating Simple IF Statements in Invent / IV_Logic_010 — Open Setup Logic, first if/else |
| [date-and-time-variables.md](date-and-time-variables.md) | Date and Time Variables / IV_015 — relative dates, UK/US/custom format, selectable days |
| [defining-and-exporting-spot-colours-from-invent.md](defining-and-exporting-spot-colours-from-invent.md) | Defining and exporting spot colours from Invent / IV_019 — spot colours become MegaEdit spot colour categories (resource set name + Standard) |
| [downloading-installing-and-enabling-invent.md](downloading-installing-and-enabling-invent.md) | Downloading, Installing and Enabling Invent — ZXP install and enable |
| [dropdown-variables-clipart-resource-sets.md](dropdown-variables-clipart-resource-sets.md) | Dropdown Variables & Clipart Resource Sets / IV_004 — clipart set + dropdown mapped to image field, constraints |
| [examples-of-advanced-grouping-in-invent.md](examples-of-advanced-grouping-in-invent.md) | Examples of Advanced Grouping in Invent / IV_029 — what each preset sets |
| [explaining-margin-and-size-specification-options-in-invent-advanced-grouping.md](explaining-margin-and-size-specification-options-in-invent-advanced-grouping.md) | Explaining Margin and Size Specification Options in Invent Advanced Grouping / IV_028 — Self vs Value vs Auto math |
| [exporting-spreads-using-invent.md](exporting-spreads-using-invent.md) | Exporting Spreads using Invent / IV_020 — Page Type / Cover Type in Setup > Other/MIS |
| [font-resource-set.md](font-resource-set.md) | Font Resource Set / IV_011 — Upload Fonts / Get OS Fonts, ttf, licence prompt |
| [full-variable-suppression.md](full-variable-suppression.md) | Full Variable Suppression / IV_Logic_007 — Clean separators between variables |
| [group-master-behaviour-in-invent.md](group-master-behaviour-in-invent.md) | Group Master Behaviour in Invent / IV_Logic_003 — Master field hides the rest of its group |
| [group-suppression-in-invent.md](group-suppression-in-invent.md) | Group suppression in Invent / IV_023 — hide-if-empty plus spread behaviour via nested groups |
| [horizontal-andor-vertical-spread-behaviour-in-invent.md](horizontal-andor-vertical-spread-behaviour-in-invent.md) | Horizontal and/or Vertical Spread Behaviour in Invent / IV_Logic_004 — Vertical/horizontal/Z spread; field order = priority |
| [how-to-increase-the-maximum-file-size-for-mex-packages.md](how-to-increase-the-maximum-file-size-for-mex-packages.md) | How to Increase the Maximum File Size for MEX Packages — admin setting for mex upload limit |
| [how-to-manually-install-invent.md](how-to-manually-install-invent.md) | How to manually install Invent — PlayerDebugMode, CEP extensions folder |
| [if-statements-with-a-multiple-condition-and-action-in-invent.md](if-statements-with-a-multiple-condition-and-action-in-invent.md) | IF Statements with a Multiple Condition and Action / IV_Logic_012 — AND/OR conditions, multiple actions |
| [if-statements-with-a-single-condition-and-action-in-invent.md](if-statements-with-a-single-condition-and-action-in-invent.md) | IF Statements with a Single Condition and Action / IV_Logic_011 — one condition, one action |
| [if-statements-with-else-and-else-if-in-invent.md](if-statements-with-else-and-else-if-in-invent.md) | IF Statements with Else and Else IF / IV_Logic_013 — multi-scenario logic |
| [image-variables-clipart-resource-sets.md](image-variables-clipart-resource-sets.md) | Image Variables & Clipart Resource Sets / IV_005 — Image variable options (Required, Allow Image Upload, Allow Clipart Resource Sets...) |
| [invent-basics.md](invent-basics.md) | Invent Basics / IV_001b — tour of Invent panel tabs |
| [invent-logic-field-actions-set-background.md](invent-logic-field-actions-set-background.md) | Invent Logic / Field Actions / Set Background / IV_Logic_018 — RGB/CMYK/spot/resource |
| [invent-logic-field-actions-set-font-and-font-formatting.md](invent-logic-field-actions-set-font-and-font-formatting.md) | Invent Logic / Field Actions / Set Font and Font Formatting / IV_Logic_020 — font, colour, size actions |
| [invent-logic-field-actions-set-image.md](invent-logic-field-actions-set-image.md) | Invent Logic / Field Actions / Set Image / IV_Logic_017 — image from variable or resource |
| [invent-logic-field-actions-set-position.md](invent-logic-field-actions-set-position.md) | Invent Logic / Field Actions / Set Position / IV_Logic_016 — x/y absolute/relative/match, top-left reference |
| [invent-logic-field-actions-set-size.md](invent-logic-field-actions-set-size.md) | Invent Logic / Field Actions / Set Size / IV_Logic_015 — absolute/relative/match/text size |
| [invent-logic-field-actions-set-text-mode.md](invent-logic-field-actions-set-text-mode.md) | Invent Logic / Field Actions / Set Text Mode / IV_Logic_021 — Normal/fixed/no rich/no formatting |
| [invent-logic-field-actions-set-text.md](invent-logic-field-actions-set-text.md) | Invent Logic / Field Actions / Set Text / IV_Logic_019 — text from variable/resource/static |
| [invent-logic-field-actions-show-hide.md](invent-logic-field-actions-show-hide.md) | Invent Logic / Field Actions / Show / Hide / IV_Logic_014 — show/hide whole field |
| [left-and-right-variable-suppression.md](left-and-right-variable-suppression.md) | Left and Right Variable Suppression / IV_Logic_006 — Suppress static text left or right of a variable |
| [megaedit-crash-course.md](megaedit-crash-course.md) | MegaEdit Crash Course! / IV_#Intro_002 — mandatory resources, editor admin menu, MEX vs MegaEdit-only features |
| [megaedit-invent-and-how-they-work-together.md](megaedit-invent-and-how-they-work-together.md) | MegaEdit, Invent and how they work together / IV_#Intro_001 — conceptual relationship, MEX file |
| [number-variables.md](number-variables.md) | Number Variables / IV_014 — min/max/step, linked to Font Size |
| [parent-variables-in-invent.md](parent-variables-in-invent.md) | Parent Variables in Invent / IV_Logic_008 — Child form variable visible based on parent value |
| [regex-text-manipulations.md](regex-text-manipulations.md) | Regex Text Manipulations / IV_016 — Condition/Replacement regex + Replacement String on text variables, phone example |
| [renaming-frames-in-invent.md](renaming-frames-in-invent.md) | Renaming frames in Invent / IV_017 — rename in InDesign Layers to replace ID numbers |
| [setting-up-basic-variable-logic-in-invent.md](setting-up-basic-variable-logic-in-invent.md) | Setting up basic variable logic in Invent / IV_010 — if/else if/else, max 10 conditions, 50 actions, Set Value/Show/Hide |
| [setting-up-the-invent-plugin-for-indesign.md](setting-up-the-invent-plugin-for-indesign.md) | Setting up the Invent plugin for InDesign / IV_001 — download, install via extension manager, restart, Window > Extensions |
| [text-library-resource-set.md](text-library-resource-set.md) | Text Library Resource Set / IV_012 — Key/Text entries, CSV with Key and Text headers |
| [updating-invent-to-the-latest-version.md](updating-invent-to-the-latest-version.md) | Updating Invent to the Latest Version / IV_026 — About screen check for updates |
| [variable-placeholders-in-invent.md](variable-placeholders-in-invent.md) | Variable Placeholders in Invent / IV_018 — several variables inside one text frame |
| [what-is-infigo-invent.md](what-is-infigo-invent.md) | What is Infigo Invent? / INTRO_004 — one-paragraph intro |
| [what-is-invent-logic.md](what-is-invent-logic.md) | What is Invent Logic? / IV_Logic_009 — Setup Logic overview |
| [what-is-spread-behaviour-in-invent.md](what-is-spread-behaviour-in-invent.md) | What is Spread Behaviour in Invent? / IV_Logic_001 — Grouped fields close gaps when one is hidden |
| [what-is-variable-suppression-in-invent.md](what-is-variable-suppression-in-invent.md) | What is Variable Suppression in Invent? / IV_Logic_005 — Static text in same field as variable disappears with it |

## Notes / gaps

- **Scripts / Hardcoded Scripts fields** in Setup → Other tab are undocumented on Academy as of May 2026. The 2023 Setup Tab article predates them.
- **Invent + Batch CSV** is a known product gap — Infigo themselves acknowledge in FAQ that batch support "is coming." User-reported in Aug 2023 comment (Rob Whitney) and still unresolved.
- `c/250 Invent Logic` harvested article-by-article 2026-12-17 (IV_Logic_001–021, see the Academy harvest table). `c/405 Advanced Grouping` not separately inventoried; its IV_027–029 pages came in via the Invent category.
- Webinars (July 2023 Intro, March 2024 Business Card Workshop) are video-only, not text-harvestable.
- The official Invent docs live on Zendesk and are surfaced through Academy — content is identical.
