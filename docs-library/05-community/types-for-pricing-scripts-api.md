---
title: "types-for-pricing-scripts — Pricing script API reference (v1)"
source: "other"
url: "https://github.com/Infigo-Official/types-for-pricing-scripts"
type: "api-ref"
date: "2026-12-17"
tags: [pricing-script, infigo-api, item-properties, job-data, es5, checkout-script, typescript-types]
relevance: "high"
---

## Summary

Grep-friendly index of every declaration in the `v1/` .d.ts files of Infigo-Official/types-for-pricing-scripts (commit 4085ad9, 2026-12-17; README badge says version 1.0.9). A pricing script is a small ES5 script run by the Infigo platform when it prices a product line (product page, post-editor, basket), for checkout attributes, and for tier-price tables. Its global objects are `Item` (the line being priced), `Session`, `CheckoutItem`, `Configuration`, `Constants` and `HelperMethods`; the price is returned with a top-level `return`. COMPATIBILITY.md says the same engine also serves checkout attribute, shipping and discount requirement scripts.

## Key takeaways

- **Job data a pricing script can read** (all on `Item`): `NumberOfPages` (-1 if not valid), `NumberOfRecords` (-1 if not valid), `JobId` (null when there is no job yet), `CanSetJobProperties` (true only when a job exists behind the item, an editor or upload job), `IsBatch`, `Versions` / `NumberOfVersions` / `IsVersion` / `VersionsSumQuantity`, `Width`, `Height`, `Length`, `Weight`.
- **Field and attribute data**: `Item.Attributes` (each `Attribute` has `Key`, `Prompt`, `Value`, `Type`, `Id`, `Values`, price/weight/size adjustments), `Item.getAttributeValue(name)`, `Item.Specifications` (`Key`, `Value`, `DefaultValue`). The types contain no member that reads MegaEdit template fields or custom data directly; whatever reaches the script does so as an attribute, specification, file info, or global CSV.
- **Uploaded file inspection**: `Item.getFileInfo(attributeId, readContent)` returns `FileInfo | null` with `MimeType`, `Size`, `NumberOfPages`, `Dimensions` (`PageSize[]`, Width/Height in points), `NumberOfRecords`, `Content`, `CsvContent`, `Error`. README: content only for files under 50KB; page count limited to PDFs under 10MB.
- **Writes**: `Item.setAttributeValue(attribute, value)` ("set the attribute value permanently"), `Session.setCheckoutAttributeValue(attribute, value)` (saved on the customer), `setTierPrice(quantity, price)`. Otherwise the script only returns a number; an exception falls back to the normal price (README).
- **Engine quirks** (COMPATIBILITY.md): ES5 only; platform strings/numbers/booleans are wrapped objects, so use `==` or `String(...)` / `Number(...)`, never `===`, and use `HelperMethods.Contains(array, value)` instead of `indexOf`; `CheckoutItem.Items` is a .NET array (use `Length`); a method call on null fails with `Function expected`; avoid reading `Item.SpecialPrice` (throws when unset); no network, modules or timers; files only from Global Additional Data and buyer uploads.
- `Item.ToJson` / `Session.ToJson` are declared but README notes they currently return an error JSON in the sandbox; use `HelperMethods.LogObject`. `Configuration.Parameters()` was removed in v1.0.9.
- Under the admin Test button `Session` is undefined (README changelog).

## API by file

### index.d.ts
- Only `/// <reference path>` lines to the files below; no declarations.

### OrderItem/Item.d.ts
- `Item` (interface) and `declare const Item` — global line object. Pricing: `Price`, `OldPrice`, `UnitPrice`, `FinalPrice`, `ProductCost`, `SpecialPrice`, `SpecialPriceStartDate`, `SpecialPriceEndDate`, `AdditionalShippingCharge`.
- Physical: `Weight`, `CanSetWeight`, `CanSetJobProperties`, `Width`, `Height`, `Length`.
- Product: `Sku`, `ActualSku`, `ProductName`, `ProductId`, `ProductGroupName`, `Categories`, `Tags`, `Specifications: Specification[]`, `Attributes: Attribute[]`.
- Quantity and job: `Quantity`, `PackQuantity`, `QuantitySelectorMode`, `IsBatch`, `NumberOfPages`, `NumberOfRecords`, `JobId`, `PricingTiers: Tier[]`, `BatchTiers: Tier[]`, `PricePerRecord`.
- Customer: `Email`, `CustomerRoles`, `Department`, `DepartmentCostCode`, `DiscountCode`.
- Cart context: `OtherOrderItems: Item[]`, `CartItems` (alias), `OrderItemIndex`, `CartItemIndex`, `IsInOtherOrderItems`.
- Versions: `Versions: ItemVersion[]`, `NumberOfVersions`, `IsVersion`, `VersionsSumQuantity`.
- Mode: `ScriptContext` (`"Product" | "CheckoutAttribute" | "LandingPageWithTierPrices"`), `IsTierPriceMode`.
- Methods: `getFileInfo(attributeId, readContent)` and `getFileInfo(attributeId, readContent, getTextFileContent)` (file uploaded to a file upload attribute), `getAttributeValue(attribute)`, `setAttributeValue(attribute, value)`, `getGlobalFileContent(filename)` (configurable file from Global Data, returns `FileInfo`), `getGlobalFileCsvContent(filename)` (`string[][] | null`), `getRowsFromLookup(filename, indexedColumnNames, columnValues)`, `ToJson(obj)`.

### OrderItem/Attribute.d.ts
- `AttributeValue` — `Value`, `Id`, `PriceAdjustment`, `WeightAdjustment`, `LengthAdjustment`, `WidthAdjustment`, `HeightAdjustment`, `PriceAdjustmentIsPercentage`, `UseTierPriceAdjustment`, `TierPriceAdjustments: Tier[]`.
- `Attribute` — `Key`, `Prompt`, `IsRequired`, `Value`, `PriceAdjustment`, `WeightAdjustment`, `PriceAdjustmentIsPercentage`, `Type` (doc lists "DropdownList", "RadioList", "Checkboxes", "TextBox", "MultilineTextbox", "Datepicker" or "FileUpload"), `Id`, `Values: AttributeValue[]`, `LengthAdjustment`, `WidthAdjustment`, `HeightAdjustment`.

### OrderItem/Specification.d.ts
- `Specification` — `Key`, `Value` (translated into the customer's language), `DefaultValue` (as entered in the admin, untranslated).

### OrderItem/Tier.d.ts
- `Tier` — `Price`, `Quantity`, `CustomerRole`.

### OrderItem/Version.d.ts
- `ItemVersion` — `JobId`, `CustomName`, `Quantity`.
- `VersionData` — `Versions`, `IsVersion`, `NumberOfVersions`, `VersionsSumQuantity`.

### File/FileInfo.d.ts
- `PageSize` — `Width`, `Height` (points).
- `FileInfo` — `MimeType`, `Size`, `NumberOfPages`, `Dimensions: PageSize[]`, `NumberOfRecords` (lines in a text/csv file), `Content: string[]`, `CsvContent: string[][]`, `Error`.

### Configuration/Configuration.d.ts
- `Configuration` / `declare const Configuration` — `ScriptConfig()` (configuration of the running script).

### Constants/Constants.d.ts
- `MessageAreas` — `All: "all"`, `ProductDetails: "productdetails"`, `PostEditor: "posteditor"`, `Basket: "basket"`, `AdminArea: "admin"`, `ProductDetailsAndPostEditor: "productdetailsandposteditor"`.
- `MessageArea` (type), `Constants` / `declare const Constants` — `MessageArea: MessageAreas`.

### Functions/Functions.d.ts
- `parseCsv(csv, hasHeaders?, delimiter?, quote?, disableNumberConversion?)` — returns `(string | number)[][] | null`.
- `setTierPrice(quantity, price)` — set the price for a quantity in the product page tier price table.

### Output/Output.d.ts
- `debug(message, location?)`, `alert(message, location?)`, `warning(message, location?)`, `error(message, location?)`, `console(message, location?)` — `message: any`; `console` writes to the browser console/logs, the others to the user interface.

### Helpers/Helpers.d.ts
- `CsvOptions` (`delimiterChar?`, `quoteChar?`, `disableNumberConverstion?`), `CsvReplacer` (type), `CsvStringifyOptions` (`delimiterChar?`, `quoteChar?`, `replacer?`), `CsvHelper` (`parse(csv, options?, disableNumberConversion?)`, `stringify(table, options?)`).
- `HelperMethods` / `declare const HelperMethods` — `FindTier(quantity, tiers, roles?)`, `GetAttributePriceAdjustment(quantity, roles?)`, `InterpolatePrice(quantity, tiers)`, `LogObject(data)`, `Contains(array, value)`, `IsObject(item)`, `IsArray(item)`, `MergeObject(target, source)`, `CSV`.

### SessionItem/Session.d.ts
- `Session` / `declare const Session` — `CartItems: Item[]`, `OtherOrderItems` (alias), `Email`, `CustomerRoles`, `Department`, `DepartmentCostCode`, `DiscountCode`, `ScriptContext`, `IsTierPriceMode`, `ToJson(obj)`, `getCheckoutAttributeValue(attribute)`, `setCheckoutAttributeValue(attribute, value)`.

### CheckoutItem/CheckoutItem.d.ts
- `CheckoutCustomer` — `FirstName`, `LastName`, `Email`, `Roles`, `DepartmentName`.
- `CheckoutCountry` — `Name`, `TwoLetterIsoCode`, `ThreeLetterIsoCode`, `NumericIsoCode`. `CheckoutStateProvince` — `Name`, `Abbreviation`.
- `CheckoutAddress` — `FirstName`, `LastName`, `Email`, `Company`, `City`, `Address1`, `Address2`, `ZipPostalCode`, `PhoneNumber`, `FaxNumber`, `Country`, `StateProvince`.
- `CheckoutItem` / `declare const CheckoutItem` — `Items: Item[]`, `Customer`, `CountryFrom`, `ZipPostalCodeFrom`, `Properties`, `Mode`, `StateProvince`, `Address`.

### Non-declaration files
- The repo also ships `README.md`, `COMPATIBILITY.md` and `examples/` (generic-pricing-script, kit); these are prose and sample scripts, not declarations.

## Related

- [[github-infigo-pricing-script-types]] — earlier summary note of the same repo.
- [[megaedit-pricing-script-item-properties]] — Item properties as documented in the MegaEdit docs.
- [[megascripts-types-documentation]] — the separate Megascript API (server-side workflow scripts).
