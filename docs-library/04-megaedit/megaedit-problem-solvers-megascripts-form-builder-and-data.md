---
title: "MegaEdit Problem Solvers: MegaScripts, Form Builder & Data"
source: "infigo-academy"
url: "https://academy.infigo.net/p/3871/-megaedit-problem-solvers-megascripts-form-builder-data-"
type: "article"
date: "unknown"
tags: [megaedit, megascripts, form-builder, batch-script, prepopulate-data, copy-content, custom-data, fit-width-by-tracking]
relevance: "high"
---

## Summary
Large compendium of MegaEdit script how-tos: Form Builder, Variable Replacement, Standard Batch (incl. regex validation), Prepopulate Data, Copy Content, Auto Fill, Bullet Point List, Mask, Layer Support, Preview Handling, barcode form fields, Form-to-Order MegaScript, Fit Width by Tracking, and Custom Data drop-down ordering/limits.

## Key takeaways
- Scripts are enabled per product at `Catalogue > Product Types > MegaEdit > MegaEdit Products > Edit > Scripts` tab (check the box, `Save Changes`; Config column holds the JSON). Several are "PRO only" or must be enabled by support.
- Placeholder not rendering with a Form Builder refactor script: check font consistency within the placeholder text, re-save with `Resave var fields (we updated variable values)` then `Update Layout`; users without a layout assignment in the layout CSV (Global Additional Data) get the product default layout.
- Budget MegaScript: `Configuration > MegaScript Instances`, choose `Budget`, `Create`; tops up EVERY user in a department individually (not pooled). Needs ACL permissions for managing/using MegaScripts.
- Single input on multiple pages is Invent-only: create a variable, set each text box `Type` to `Variable`, export MEX. In Form Builder each page needs its own input.
- Barcode script: `Add Barcode` button; config tab fields `Type` (STD-25/INT-25/QR Code/Data Matrix...), `Value`, `Encoding Mode` (Data Matrix only: BASE256/ASCII/C40/TEXT/X12), `Auto Scale`, `Show Human Readable`, `Margin Human Readable`, `Font Size`, `Barcode colour`. Injecting external data needs a custom MegaScript (chargeable).
- Form Builder + barcode: needs barcode field and `Form Builder Refactored` script enabled by Helpdesk; set barcode field as form entry with `Barcode field` / `Fixed Barcode field` switches; `barcodeFieldOptions` lists types (Label, Value, DefaultValue, Active) - default shows only QR; types incl. std25, int25, ean8, ean13, upc, upce, code11, code39, code93, codabar, msi, itf14, qr, datamatrix.
- Free Autofill / Layout Based Autofill (script): fills empty image fields from a media album; `Start Fresh` replaces placed images. Copy Content: give the master field a `Name` and tag `source`, name targets identically WITHOUT `source`; tag `contentOnly` on targets to take their own formatting. For Auto Fill + Copy Content: number of album pictures X = number of uniquely named `source` fields Y, sources placed top-left first.
- Prepopulate Data script: button greyed until a text field is selected; ONE selection per field; options include Job Id, Product Id, Customer Title/Full Name/First/Last Name/Email, address lines, Company, Country, Phone, Postal Code, Language etc. Custom registration fields via tags `prepopulate_Custom1` (1-3) and avatar `prepopulate_avatar`. Must view as a registered user (not admin, even emulating). Save product default.
- Form-to-Order Automation MegaScript: Admin > MegaScripts > Add New, `Trigger Type` = `On Event`, `Place Order` (or `Form Submit`); config JSON has customer/order mappings using `${email}` style variables, default variables, `successPage` / `errorPage`, `logLevel: 4` for debug; attach in Connect > Scripting.
- Variable Replacement script config: `VariableTag` ("form-ph"), `Placeholder {Start "[++", End "++]"}`, `Mode` (`UI`, `No Ui`, `UI with opt out`, `Sidebar`), `SelectArea`, `TextAreas` [], `ProportionalScaling {SeparatorRegExp, MaxFontSize, MinFontSize, Tag}`, `CombineTag`; per-placeholder scale via `[++Name:Factor++]`. Must view as non-admin to see the form.
- Standard Batch Script validation: needs `Standard Batch Script` enabled and `Batch Source` = CSV; config `validateData: true`, `disableAddToBasket: false|true`. Editor `Manage Placeholders` assigns regex ("Verification Items") and trim action (`Trim`, `Trim Left`, `Trim Right`). Full config list includes `hidePlaceholder`, `display` ("top"/"right"), `useOnlyCSVUpload`, `autoExecute`, `hideBatchUi`, `mapping{...}`, `csvOptions{...}`, `images{support, albumName, validate, overrideStaticImages}`, `minimumRecordCount`, `requiredMapping`, `layoutBatch{columnName, defaultLayout, defaultCategory, handleMissingLayouts}`. Placeholder format `[++Name++]`; placeholder names must match CSV headers.
- Mask support script: tag a field `mask`; it stays top layer, new fields go behind. Layer Support script: objects default to tag `layer_1`; higher layer number arranges above; sequence number is unaffected.
- Text Flow: name fields (`Details` tab, General), then `Advanced text` tab pick the target field per field; one default format is shared; not across pages (ticket "Advanced Product layout script"). Bullet Point List: see the Getting Started note; text field tag `bulletpointlist`; `position` width/height in pts, colour as hex or CMYK `c:m:y:k`.
- Preview Handling script: page tags (`Edit page data`) `print` (output only, hidden in editor) and `preview` (editor only, not in output); then save product default.
- Limit text to box: field `Movement Restriction` = `Fixed` and `Text Type Mode` = `Restricted` (second tab); shows warning; not a character count limit.
- Dynamic Form Builder: field tags `ImageField`, `ClipartField`, `ClipartAlbums_XXXX`, `MaskField`, `MaskCategories_XXXX`, `NoOptions`, `TextField`, `TextArea`, `PredefinedText`, `BackgroundColor`, `CustomField`; page tags `AllowLayoutSelect`, `LayoutCategories_XXXX`, `AllowBackgroundSelect`, `BackgroundCategories_XXXX`; tags joined with `|` no spaces. Script config: `RenderFormInCustomTab`, `ShowFieldsAllPages`, `AllowCanvasSizeSelect`, `SizeControlAttribute`, `IgnoreMegaEditLayoutHandling`, `SaveFieldsToAttributes`, `fieldGroups`, `paddingFactor`, `zoomEnabled`, `useGallery`, `useTextOptions`, `useImageOptions`, `useLayoutQuickSelect`, `useLanguageStringsForFieldTitles`, `layoutCategoryFilter`, `startOnLoadLayoutQuickSelect`, `layoutSelectTitle`, `layoutMapping`, `syncLayoutWithAttribute`, `syncLayoutWithAttributename`, `predefinedText`. Field `Name` = form label; `Sequence number` = order; language strings `dynamicui.layoutselecttitle`, `dynamicui.backgroundselecttitle`, `dynamicui.canvasselecttitle`. Set `Do Not Select` and `Fixed Text` on form-driven fields. Attribute-driven values via tag `LoadFromAttribute_<Attr>~<Target>` (targets Layout, Background, Clipart, Tint, Mask, Colour, Value) and `SaveToAttribute_<name>`.
- Fit Width by Tracking: text options > Advanced; requires `Fit to Box` on; then `Fit Width by Tracking` plus `Min / Max / Target Character Spacing` (pt per character, negative = tighter). Tracking only condenses; font shrinks after Min is hit; to fix the font set Fit to Box Min Font Size = Max Font Size. Suggested: Min about -10% of font size, Target about -5%, Max 0. Also available in Invent panel ("Fit width by tracking" under Fit to box); values travel in the .mex.
- Email-prefix field guard: Invent `Regex Text Manipulation` validation pattern `^[^@\s]+$` blocks @ and whitespace so a pasted full address doesn't duplicate an auto-appended domain.
- Custom Data drop-downs (`Configuration > Resources > Custom Data > Manage`): `Sort Column` + `Save` sets order (also saves `Sort Descending`); `Delete all data` removes records immediately and clears the sort; uploads always ADD rows (re-uploading duplicates); `Custom Data Max Page Size` caps results at 100 (only Infigo Support can raise); `Department Selection` affects who sees records and must be set BEFORE upload; download CSV holds up to 10,000 records; a script's own sort order overrides the category's.

## Code / config snippets
```
{ validateData: true, disableAddToBasket: false }
```
```
{
  VariableTag: "form-ph",
  Placeholder: { Start: "[++", End: "++]" },
  Mode: "UI",
  TextAreas: ["Footer", "Body"],
  ProportionalScaling: { SeparatorRegExp: "\\s*:\\s*", MaxFontSize: 40, MinFontSize: 20, Tag: "form-ps" },
  CombineTag: "form-region-"
}
```

## Related
[[megaedit-scripts-config]] [[megaedit-batch-csv-upload]] [[megaedit-barcodes]] [[invent-centrally-managed-dropdowns]] [[megaedit-problem-solvers-getting-started-and-editor-how-tos]] [[megaedit-problem-solvers-canvas-layouts-and-output]]
