---
title: "types-for-megascript — Megascript API reference (v1)"
source: "other"
url: "https://github.com/Infigo-Official/types-for-megascript"
type: "api-ref"
date: "2026-04-07"
tags: [megascript, infigo-api, dynamic-product, order-product-variant, custom-data, file-instance, typescript-types]
relevance: "high"
---

## Summary

Grep-friendly index of every declaration in the `v1/` .d.ts files of Infigo-Official/types-for-megascript (commit 3df80aa, 2026-04-07). A Megascript is a server-side script run by the Infigo storefront (not by MegaEdit); the global `Run` object is its entry point and exposes the request, response, customers, products, orders, files, custom data, carts and so on. A script can be triggered several ways (see `MegascriptInstanceFlag`: background, via API, from a dynamic product, output creation, async, event). Descriptions below come only from the doc comments and signatures in the .d.ts files; the README only covers npm install.

## Key takeaways

- **Dynamic products**: `DynamicProduct` (constructor `new (id: number)`) can `Load(dpId)`, `LoadFromJob(dopId)` or `LoadFromFile(json)`, then read/write fields with `GetFieldText` / `SetFieldText` / `SetFieldFile`, and render with `PrepareAppearance*`, `Impress(fileInstance)` and `ImpressOn(targetPage, sourcePage)`. Field kinds are `DynamicFieldType` (`TextField`, `ImageField`, `PathField`, `CustomField`).
- **No product create/edit API**: `Run.Products` only has `FindById`, `FindByIds`, `FindBySku`, `FindByExternalId`, `FindByTextValue`, plus `AccessPermission`. Nothing in these types creates or changes a product (or a MegaEdit template).
- **Things a script can create or change**: orders (`Orders.RecordOrder`, `Order.*` setters, `UpdateCustomData`), jobs/order lines (`OrderProductVariant.SetOutputFile`, `SetStatus`, `SetCustomStatus`, `SetQuantity`, `Cancel`, `UpdateCustomData`), carts (`CartManagement`), customers (`Customers.Create` / `Update`), saved quotes (`SavedQuotes.Create` / `Update`), custom data categories (`CustomDataCategoryObjects.Save` / `Delete`), files and PDFs (`FileInstance`, `PdfInstance`).
- **Job data readers**: `FileInstance.LoadMetaData(metaData?: MetaDataToLoad)` returns `JobMetaDataInstanceObject` whose `JobData` is a `DataItemObject` (an `OrderProductVariant` plus order/customer/address fields). `OrderProductVariant.LoadMetaData(metaDataToLoad?: number)` does the same from the job itself.
- `Run.CustomDataCategory` (`CustomDataCategoryObjects`) is callback-based (`callback: (success: boolean) => void` etc.), unlike most other objects.
- Several declarations are duplicated across files with differing shapes (`PagedList` has `Data` in `Shared.d.ts` but `List` in `Customer.d.ts`; `Department` is declared in both `Customer.d.ts` and `Department.d.ts`). Treat shapes as unverified until tested at runtime.
- `Logger` / `Configuration` are shared globals: `Configuration.ScriptConfig()` returns the script config; `Configuration.Parameters()` is documented as returning `null` (not yet supported).

## API by file

Files are listed in the order of `v1/index.d.ts`. Folder: `v1/RunObject/` unless stated.

### Run.d.ts
- `Run` / `declare const Run` — run context. Properties (all typed objects below): `Request`, `Customers`, `Response`, `TriggerMode` (`MegascriptInstanceFlag`), `MegaScriptInstance`, `Links`, `ExternalApi`, `Products`, `Orders`, `Database`, `UploadLocation`, `CartManagement`, `MessageHandler`, `Parse`, `CurrentContext`, `File`, `HotFolder`, `Departments`, `CustomDataCategory`, `Data`, `OrderProductVariants`, `MisPlugins`, `EditableContent`, `Configurations`, `PdfHelper`, `Locker`, `Helper`, `SavedQuotes`, `Reporting`, `DateTime`, `PriceHelper`, `Countries`, `AddRunLogEntry`, `Progress`, `CurrentMessage`.
- Methods: `GenerateMegaScriptLink(parameters, additionalParameters)`, `RequestTime(time)`, `Die()` (terminates the run), `IsExecutionCancelled()`, `ExecuteMegaScriptAsync(megascriptInstanceName, parameters?, jobName?, isHeavy?, priority?)`, `SymphonyStatsStart()`, `SymphonyStatsStop(count)`.
- `MegascriptInstanceFlag` enum: `RunBackground`, `PurgeManually`, `TriggerViaApi`, `FromDynamicProduct`, `OutputCreation`, `AsyncExecution`, `Event`.

### Dynamic/DynamicProduct.d.ts
- `DynamicProduct` — dynamic product interface. Members: `GetFieldText(fieldName)`, `SetFieldFile(fieldName, fileObj: FileInstance)` (usually for image fields), `SetFieldText(fieldName, text)`, `PrepareAppearanceWith(width, height)`, `PrepareAppearance()`, `Impress(fileInstance)` (impress the product onto a file), `ImpressOn(targetPage: PdfPage, sourcePage: number)`, `readonly NumPages`, `GetPageSize(pageIndex)` (returns `Rectangle | null`), `GetFieldNames()`, `GetFieldIds(pageIndex)`, `GetFieldById(fieldId)` (returns `DynamicProductField`), `GetFieldDetails(fieldName)` (returns `DynamicFieldModel`), `readonly Loaded`, `Load(dpId)`, `LoadFromJob(dopId)` (load from a job by the dynamic order product ID), `LoadFromFile(json: string)` (doc: load from a JSON string). Setters and `Load*` return boolean success.
- `DynamicProductConstructor` — `new (id: number): DynamicProduct`, `readonly prototype`.
- `declare const DynamicProduct: DynamicProductConstructor`.

### Dynamic/DynamicProductField.d.ts
- `DynamicProductField` — single field: `GetFieldText()`, `SetFieldText(text)`, `GetFieldDetails()`. Also `declare const DynamicProductField`.
- `DynamicFieldModel` (type) — `Type: DynamicFieldType`, `CustomData: CustomDataModel`, `Name`, `Value`.
- `CustomDataModel` interface (`Type: string`) and `declare const CustomDataModel`.
- `DynamicFieldType` enum — `TextField`, `ImageField`, `PathField`, `CustomField`.
- `FieldTypes` enum — `Barcode = 'Catfish.BarcodeField'`, `Chart = 'Catfish.ChartField'`, `BasicDraw = 'Catfish.BasicDrawField'`.

### Address.d.ts
- `Address` — `Id?`, `FirstName`, `LastName`, `FullName`, `CompanyName`, `AddressLine1`, `AddressLine2`, `Town`, `ZipPostalCode`, `StateProvince`, `Country`, `Telephone`, `FaxNumber`, `Email`, `MisConfigurations: MisConfigType[]`.

### Attribute.d.ts
- `ProductSpecificationAttributes` — `Name`, `Value`, `ShowOnProductPage`, `HideFromCustomer`, `DisplayOrder`.

### Budgets.d.ts
- `Budgets` — `GetAvailableBudgetTotal(customerObj)`, `GetAvailableBudgets(customerObj, validOnly?)`, `AddBudget(customerId, amount, expiresOnUtc?, sendEmail?, associatedOpvId?)`, `ClearBudget(budgetId)`, `BulkAddBudget(customerIds, amount, expiresOnUtc?, sendEmail?)`.
- `Budget` — `Id`, `CustomerId`, `Amount`, `Type`, `CreatedOnUtc`, `ExpiresOnUtc`, `PurchasedWithOrderProductVariantId`, `UsageHistory`, `GetRemainingAmount()`, `IsBudgetValid()`, `UseBudget(amountInstance, orderObj, details)`, `Clear()`.
- `BudgetUsageHistory` — `BudgetId`, `UsedWithOrderId?`, `UsedValue`, `Budget`, `Details`.

### Cart.d.ts
- `CartManagement` / `declare const CartManagement` — `AddItemToBasket(sci: AddToBasketObjectInstance)` (returns `MsBaseModel<ShoppingCartItemObject>`), `UpdateShoppingCartItem(sci)`, `ClearCart(customer, shoppingCartType?)`, `DeleteItemFromBasket(sci)`, `GetCartItemCount(customer, shoppingCartType?)`, `GetItemsFromBasket(customer, shoppingCartType?)`.
- `ShoppingCartItemObject` (+ `declare const`) — `readonly Id`, `readonly CustomerId`, `readonly ProductId`, `Quantity`, `DeliveryType: string[]`, `Group: GroupObject`, `Attributes`, `ExtraData`, `Type: MsShoppingCartItemType`, `LinkedJob: LinkedJobObject`, `QuoteId`, `SetExtraData(key, value)`.
- `ShoppingCartItemCount` — `ItemsCount`, `Count`.
- `LinkedJobObject` — `Id`, `Type: ProductType`. `GroupObject` — `Id`, `Name`.
- `AddToBasketObjectInstance` — `Customer`, `Product`, `Quantity`, `DeliveryType`, `Attributes`, `Type`, `SavedQuoteId?`. `AddToBasketObjectInstanceConstructor` — `new ()`, `prototype`. `declare const AddToBasketObject`.
- `MsShoppingCartItemType` enum — `ShoppingCart = 1`, `Wishlist = 2`, `SavedBasket = 3`, `Api = 4`.

### Context.d.ts
- `CurrentContextObject` — `OutputMode`, `OutputFile: FileInstance`, `JobId`, `Parameter`, `CallingMegaScriptInstanceId`, `CallingMegaScriptInstanceName`, `QueuedOn`, `Event: EventObject`, `CreateBackup()`, `HasBackup()`, `RemoveBackup()`, `GetBackup()`.
- `OutputFile` (extends `FileObject`).
- `JobMetaDataInstanceObject` — `IsLoaded`, `JobData: DataItemObject`.
- `DataItemObject` (extends `OrderProductVariant`) — `FullId`, `OrderDateUtc`, `OrderLineNotes`, `OrderNotes`, `CustomerId`, `CustomerEmail`, `OrderItemsNumber`, `OrderItemsSetSize`, `Billing`, `Shipping`, `ShippingMethod`.
- `EventObject` — `Name`, `Parameter`, `Result`.

### Countries.d.ts
- `Countries` — `GetCountries()`, `GetByIsoCode(countryNameOrIsoCode)`.
- `ApiCountry` — `readonly Id`, `Name`, `AllowsBilling`, `AllowsShipping`, `TwoLetterIsoCode`, `ThreeLetterIsoCode`, `NumericIsoCode`, `Published`, `DisplayOrder`.

### CustomData.d.ts
- `CustomDataCategoryObjects` (+ `declare const`) — callback-style: `GetCategories(optionalNamePattern, callback)`, `Get(categoryOrId, page, pageSize, callback)`, `Save(categoryOrId, itemKey, obj, callback)`, `Refresh(categoryOrId)`, `Delete(categoryOrId, itemKey, callback)`, `Search(categoryOrId, key, value, page, pageSize, exactMatch, callback)`, `SearchPaged(filter: CustomDataSearchObject, callback)`.
- `CustomDataSearchObject` — `PageIndex`, `PerPage`, `ExactMatch`, `Key`, `CustomDataCategory`, `Query`. `CustomDataSearchObjectConstructor` (`new ()`, `prototype`) and `declare const CustomDataSearchObject`.
- `CustomDataCategoryObject` — `id`, `name`, `count`, `exampleData`.

### Customer.d.ts
- `Customer` (+ `declare const`) — `Id?`, `Guid?`, `Username`, `Email`, `Password`, `Active?`, `Title`, `Gender?`, `FullName`, `FirstName`, `LastName`, `DateOfBirth?`, `Custom1`, `Custom2`, `Custom3`, `IsAdmin`, `CustomerRoles`, `Department`, `TimeZoneId`, `IsTaxExempt?`, `AffiliateId?`, `PrintLocationId`, `PrintLocationName`, `AdditionalAttributes: CustomerAttributeType[]`, `PromotionCardNumber`, `PromotionCardPoints?`, `VatNumber`, `VatNumberStatus?`, `CompanyName`, `AddressLine1`, `AddressLine2`, `City`, `ZipPostalCode`, `StateProvince`, `Country`, `Phone`, `Fax`, `BillingAddress`, `ShippingAddress`, `Addresses`, `WorkflowTrustLevelEnabled`, `WorkflowTrustLevel?`, `Approvers`, `BudgetManagers`, `AdminContent`, `CreatedOn?`, `LastActivityDate?`, `LastIpAddress`, `LastVisitedPage`, `MisConfigurations`, `LoginMessage`, `ApplyDefaultStyling`, `NotifyMis`.
- `Customers` — `Budgets`, `FindById`, `FindByEmail`, `FindByUsername`, `FindByGuid`, `Create(customer)`, `Update(customer)`, `FindByExternalId`, `StartSearch()`, `UpdateExternalId(customerId, externalId, pluginSystemName)`, `GetDepartment(customerId)`.
- `CustomerAttributeType` (`Key`, `Value`); `SearchParam` enum (`Exact = 0`, `Contains = 1`).
- `CustomerSearch` — `LoadAll`, `LoadEmail`, `LoadUsername`, `LoadDepartment`, `IncludeInactive`, `SetPageIndex`, `SetPageSize`, `InDepartment`, `InRole`, `ExceptRole`, `WithAttribute`, `InFirstName`, `InLastName`, `InEmail`, `InExternalId`, `InUsername`, `GetAllDetailed`, `InIds`, `InTerms`.
- `CustomerSearchTermProperty` enum — `Name = 1`, `CustomReference = 2`, `FirstName = 3`, `LastName = 4`, `Email = 5`, `Username = 6`, `Company = 7`.
- Also declared here: `Department` (`Id`, `Name`), `PagedList<T>` (`TotalCount`, `PageIndex`, `PageSize`, `List`), `MsAccessPermissionCheckResult` (`Product`, `IsAllowed`, `Reason`), `MSAccessPermissionLoadContext` (`ProductLoad`, `ProductVariant`).

### Database.d.ts
- `Database` — key/value store: `ApplicationName`, `Keys(optionalPrefix)`, `AddOrUpdate(key, value)`, `Get(key)`, `Delete(key)`, `GetData(optionalPrefix)`.
- `DataBaseEntry` — `Key`, `Value`.

### DateTime.d.ts
- `DateTime` — `FormatDateTime(dateTimeObj)`.

### Department.d.ts
- `DepartmentObject` — `FindById(id)`, `FindByCostCode(costCode)`, `GetMisConfiguration(departmentId, pluginSystemName)`.
- `Department` — `Id`, `CostCode`, `Name`, `Description`, `PLCode`, `Email`.

### EditableContentObject.d.ts
- `EditableContentObject` — `FindById(id)`, `FindBySystemName(systemName)`.
- `EditableContentObjectInstance` — `readonly Id`, `readonly SystemName`, `readonly Title`, `readonly Body`, `GetHtml(tokenObject)`.

### ConfigurationsObject.d.ts
- `ConfigurationsObject` — `GetAllShippingMethodNames()`, `GetSetting(groupName, settingName)`, `GetStoreBillingAddress()`, `GetDefaultCountryIsoCode()`.
- `MSShippingMethod` — `Name`, `Description`, `DisplayOrder`.

### ExternalApi.d.ts
- `Execution` — `source`, `action`, `header`, `query`, `body`, `parameter`, `raw`, `sendAsForm?`.
- `ExternalApi` — callback-style HTTP: `Execute(executionObject, callback)`, `Get(source, action, query, callback)`, `PostForm(source, action, body, callback)`, `PostJson(source, action, body, callback)`, `PostRaw(source, action, body, callback)`.

### FileDirectory.d.ts
- `FileDirectory` — `Id`, `Name`, `BasePath`, `CanCreateSiblingFiles`, `ListFiles(pattern?)`, `ListDirectories(pattern?)`.

### Files.d.ts
- `FileInstance` (+ `FileInstanceConstructor`: `new(file: string, folder: FileDirectory)`; `declare const FileInstance`) — `Name`, `Extension`, `MimeType`, `FullName`, `FileSize`, `Exists`, `LastAccessTimeUtc`, `LastWriteTimeUtc`, `CreationTimeUtc`, `Delete()`, `GetBase64()`, `GetSha256()`, `Move(newName, newTarget)`, `Copy(newName, newTarget)`, `SaveText(text)`, `SaveBase64(base64)`, `SaveBinary(data)`, `LoadText()`, `LoadBinary()`, `LoadMetaData(metaData?: MetaDataToLoad)`, `CreatePdfWithDynamicTemplate(templateXml)`, `OpenAsPdfDocument(password?)`.
- `MetaDataToLoad` enum (flags) — `Job = 1 << 1`, `Customer`, `TemplateTexts`, `CustomerAttributes`, `CheckoutAttributes`, `OrderProductVariant`, `SpecificationAttributes`, `Tags`, `StatusHistory`, `Attributes`, `OrderBillingAddress`, `OrderShippingAddress`, `OrderShippingInfo`, `All`.
- `FileObject` — `CreateTemporaryFolder()`.

### HelperObject.d.ts
- `HelperObject` — `IsValidEmail(email)`, `Encrypt(text)`, `Decrypt(text)`.

### HotFolder.d.ts
- `HotFolderObject` — `GetHotFolderById(id)`.

### Job.d.ts
- `JobStatus` — `readonly Id`, `readonly Info`, `readonly Status`, `readonly CustomStatus`, `SetInfo(info)`.

### Link.d.ts
- `Links` — `MegaScriptLink(parameters, additionalParameters)`, `ImpersonateLink(customerObj, redirectUrl?, logoutUrl?)`, `ImpersonateLinkAjax(customerObj, logoutUrl?)`, `CanImpersonate(customerObj)`.
- `MegascriptLinkParam` — `instanceName`, `accountId?`.

### Megascript.d.ts
- `MegascriptInstance` — `Name`, `RunBackground`, `IsCronInterval`, `CronExpression`, `Enabled`, `PurgeManually`, `TriggerViaApi`, `MaxDownloadSize`.
- `MegascriptInstanceListObject` — `Current`.

### Locker.d.ts
- `LockerParameters` (`RetryTimeoutInSeconds`); `LockerObject` — `DoLocked(lockKey, action, parameters)`.

### Message.d.ts
- `MessageHandlerObject` — `SendMessage(message)`, `SendMessageByTemplate(templateName, toEmail, data)`, `GetTemplateBody(templateName, data)`, `IsActive(templateName)`, `GetShippingRecipient(orderId)`.
- `MessageContextObject` — `AddTokens`, `SetBccEmailAddress(messageTemplateName)`, `UseTemplate`, `SetBody`, `SetEmailAccountId`, `SetSubject`, `SetLanguageId`, `SetToEmail`, `SetToName`, `AppendAttachment(fileInstance)`, `GetToEmail`, `GetBccEmailAddresses`, `Tokens`. `MessageContextObjectConstructor` (`new (toEmail, toName)`), `declare const Message`.
- `MessageTokenBuilderObject` — `AddOrder`, `Add`, `AddCustomer`, `AddProduct`, `AddHotFolder`, `AddOrderProduct`, `AddBudget`, `AddAccount`, `AddCommon`.
- `Recipient` — `ToName`, `ToEmail`.

### Mis.d.ts
- `MisConfigType` (+ `declare const`) — `Id`, `PluginSystemName`, `ExternalId`.
- `MisPluginsObject` — `GetPluginList()`, `GetPluginActions(systemName)`, `ExecuteAction(systemName, action, inputFiles, parameters)`.
- `MisExecuteActionResponseObject` — `Success`, `Result`, `OutputFiles`.

### Order.d.ts
- `Order` — `Id`, `OrderStatus`, `ShippingStatus`, `PaymentStatus`, `ShippingAddress`, `BillingAddress`, `CustomerId`, `ImpersonatingUserId`, `AdditionalData`, `CheckoutAttributes`, `ShippingMethod`, `AssignedDepartmentId?`, `OrderNotes`, `OrderLineItems: OrderProductVariant[]`, `CreatedOnUtc`, `UrlForCustomer`, `TrackingNumber`, `ExtraData`, `CustomTag1`..`CustomTag4`, `CustomData1`, `DeliverBy`, `DispatchBy`; methods `CaptureOrder()`, `UpdateShippingStatus(shippingStatus)`, `UpdatePaymentStatus(paymentStatus)`, `GetInvoice(keyValues?)`, `GetPackingSlip(keyValues?)`, `UpdateCustomData(keyValues)`, `SetTrackingNumber(trackingNumber)`, `SetStatus(status)`, `Cancel(notifyCustomer, notifyMis)`, `SetExtraData(key, value)`, `AddOrderNotes(note, displayToCustomer?)`.
- `Orders` — `FindById(id)`, `FindByOrderProductVariantId(id)`, `StartSearch()`, `ValidateRecordOrder(order: RecordOrderModel)`, `RecordOrder(order: RecordOrderModel)`, `SearchOrderByCustomTags(tagType, phrase, pageIndex, pageSize, exactMatch, orderAscending)`, `SearchOrderProductVariantByCustomTags(...same...)`.
- `OrderSearch` — `WithOrderStatus`, `WithShippingStatus`, `WithPaymentStatus`, `ForCustomer`, `ForImpersonator`, `Since`, `Until`, `LoadOrderData`, `OrderBy`, `OrderByDescending`, `FindAll(pageIndex, pageSize)`.
- Enums: `CustomTagType` (`CustomTag1 = 1`..`CustomTag4 = 4`); `OrderLoadType` (`All`, `None`, `ShippingAddress`, `BillingAddress`, `CheckoutAttributes`, `Department`, `OrderLineItems`, `ExtraData`); `OrderOrderBy` (`Id`, `CreatedDate`, `Customer`); `OrderDirection` (`Asc`, `Desc`).
- `CustomDataUpdateModel` — `CustomTag1?`..`CustomTag4?`. Also augments global `Date` with `[Symbol.toPrimitive]` overloads.

### OrderProductVariant.d.ts
The job / order line object.
- `OrderProductVariant` — properties `JobProcessingFolderPath`, `OrderId`, `Name`, `Sku`, `Id`, `JobId`, `TypeLetter`, `Type`, `ProductName`, `ProductTags`, `UnitPriceExclTax`, `UnitPriceInclTax`, `PriceExclTax`, `PriceInclTax`, `Quantity`, `ShippedQuantity`, `AttributeSummary`, `Attributes`, `Weight`, `ShortDescription`, `AdminComment`, `OrderProductStatus`, `NumberOfRecords`, `ProcessingType`, `NumPages`, `PONumber`, `History`, `SpecificationAttributes`, `Product`, `Height`, `Width`, `Length`, `IsCancelled`, `Quote`, `CustomTag1`..`CustomTag4`, `DeliveryType: ProductDeliveryType[]`, `CustomData1`, `CustomData2`, `ExtraData`.
- Methods: `GetOutputFile()`, `SetOutputFile(file)` (returns `OutputResult`), `LoadMetaData(metaDataToLoad?)`, `GetPreviewFile(page?)`, `GetJobTicket(keyValues?)`, `GetPackingSlip(keyValues?)`, `GetInvoice(keyValues?)`, `CreateBackup()`, `HasBackup()`, `RemoveBackup()`, `GetBackup()`, `SetStatus(status, description)`, `SetCustomStatus(status, description)`, `SetCustomHiddenStatus(status, description)`, `GetLatestStatus()`, `GetStatusHistory()`, `Remove(statusObject)`, `UpdateCustomData(keyValues)`, `ClearJobFolder(deleteStatus)`, `Cancel()`, `SetQuantity(quantity)`, `SetExtraData(key, value)`, `ReleaseQuoteResources()`.
- `OrderProductVariantsObject` — `FindById(id)`. `OutputResult` — `Success`, `Message`, `ThumbnailsUrl`. `ResultObject` — `Id`, `Success`, `Errors`.

### ParseObject.d.ts
- `ParseObject` — `ParseXml(xml)`, `IsXml(xml)`, `ToJsonExtractor(obj)`. `JsonExtractorObject` — `SelectToken(path)`, `SelectTokens(path)`.

### PdfGeneralObject.d.ts
- `PdfGeneralObject` — `DeleteUnusedOptions(a, gap)`, `CompareDocuments(a, b, password)`, `IsEncrypted(file)`, `Combine(target, fileData)`.

### PdfInstance.d.ts
- `PdfInstance` — `DrawDynamicTemplate(templateXml, startPage)`, `CreateLayer(name, visible?, intent?)`, `ApplyProfile(profileName, variablePlaceholder)`, `GetLayerAt`, `LayerCount`, `PageCount`, `ImageCount`, metadata `Author`, `Creator`, `Keywords`, `Producer`, `Subject`, `Title`, `DocumentId`, `VersionId`, `Manager`, `DerivedFrom`, `ManagedFrom`, `Custom: IPdfMetaData`, `SetPageSplitInformation`, `RemoveSignaturePermissions`, `RemoveStructureInformation`, `RemoveTransparencyGroups`, `PdfaConformance`, `FlattenControls`, `ImportFdf`, `ExportFdf`, `AddAttachement`, `Save(file?, createHumanReadable?, linearize?, producePdfA?, doNotSyncMetaData?)`, `Close`, `IsOpen`, `Clear`, `AppendPdfFile`, `InsertPage`, `AddPage`, `DeletePage`, `DeletePages`, `SwapPages`, `MovePage`, `GetPageAt`, `ExtractPages`, `ExtractText`, `Dispose`.
- `PdfPage` — `DrawDynamicTemplate`, `Draw(page, x, y, width, height, angle, layerObject?)`, `GetImageCount`, `ExtractText`, `SaveAsPdf`, `SaveAsImage(target, width, type, bgColor?)`, `OptimizePage`, `Width`, `Height`, `CropBox`, `ArtBox`, `BleedBox`, `TrimBox`, `MediaBox`, `Rotation`, plus page-collection style members `PageCount`, `Clear`, `AppendPdfFile`, `ExtractPages`, `GetImageAt`, `InsertPage`, `AddPage`, `DeletePage`, `DeletePages`, `SwapPages`, `MovePage`, `GetPage`.
- `PdfLayer` (`Name`, `Visible`, `Layer`); `ApplyProfileResult` (`Success`, `Output`, `Report`); `PdfImage` (`Save`, `Resize`, `Scale`, `Recompress`, `Width`, `Height`, `BitsPerComponent`, `ComponentCount`); `Rectangle` (`X`, `Y`, `Width`, `Height`); `IPdfMetaData` (`CustomValues`).

### PriceHelper.d.ts
- `PriceHelper` — `FormatCurrency(numberInstance)`. `NumberInstance` — `Value`, `ToExponential`, `ToFixed`, `ToLocaleString`, `valueOf`.

### PrintLocation.d.ts
- `PrintLocation` — `Name`, `Description`.

### Product.d.ts
- `Product` — `Id`, `Name`, `ShortDescription`, `FullDescription`, `AdditionalDescription`, `AdminComment`, `Published`, `Deleted`, `Tags`, `Score?`, `NumberOfViews?`, `SkipProductDetailsPage`, `AllowCustomerReviews`, `RequiresApproval`, `HomePageProductOrder?`, `ShowOnHomePage`, `CustomProductClass`, `PrintLocation?`, `AdditionalTabText`, `EmbedVideoCode`, `Preview360`, `Categories`, `RelatedProducts`, `CrossSells`, `SpecificationAttributes`, `MetaKeywords`, `MetaDescription`, `MetaTitle`, `SeName`, `OpenGraphTitle`, `OpenGraphDescription`, `OpenGraphPictureUrl`, `ProductVariant`, `Pictures`.
- `Products` — `FindById`, `FindByIds`, `FindBySku`, `FindByExternalId`, `FindByTextValue(filter: ProductFilterModel)`, `AccessPermission`.
- `ProductTag`, `ProductCategory`, `RelatedProduct`, `ProductCrossSells`, `ProductPicture`; `AccessPermission` — `CheckPermission(customer, products, includeReason, loadContext)`.
- Enums: `ProductDeliveryType` (`Digital = 'digital'`, `Print = 'print'`); `ProductType` (`Nop`, `Infigo`, `MultiPart`, `Dynamic`, `Sms`, `Custom`, `Symphony`, `PdfStatic`).

### ProductSearch.d.ts
- `ProductFilterModel` — `Query`, `Flags`, `PublishedOnly`, `UseAccessPermission`, `Fuzziness`, `PerPage`, `PageIndex`, `ProductTypes`, `LoadContext?`, `IgnoreTotalCount`, `Localizable`, `UseWildCardSearch`, `SortBy`, `SortDirection`. `ProductLoadContext` — `ProductLoad`, `ProductVariant`.
- Enums: `ProductSortDirectionEnum` (`Asc`, `Desc`); `ProductSortingEnum` (`BestMatch`, `Id`, `DisplayOrder`, `Name`, `Price`, `CreatedOn`, `Sku`, `Published`); `ProductLoadType` (`All`, `None`, `Url`, `Categories`, `CrossSells`, `RelatedProducts`, `PrintLocation`, `Pictures`, `SpecificationAttributes`, `Tags`); `ProductVariantLoadType` (`All`, `None`, `ExternalIds`, `PriceScript`, `Discounts`, `ProductGroup`, `TaxCategoryIds`, `TierPrices`, `Attributes`, `DeliveryType`, `ProductType`, `Download`); `ProductGetFlags` (`All`, `Name`, `ShortDescription`, `LongDescription`, `Sku`, `Tags`, `SpecAttributes`, `ExternalId`).

### ProductVariant.d.ts
- `ProductVariant` (+ `declare const`) — `Id`, `Sku`, `Type`, `ProductGroup`, `PriceScript`, `Price`, `OldPrice`, `ProductCost`, `SpecialPrice`, `SpecialPriceStartDateTimeUtc`, `SpecialPriceEndDateTimeUtc`, `DisableBuyButton`, `DisableWishlistButton`, `CallForPrice`, `CustomerEntersPrice`, `MinimumCustomerEnteredPrice`, `MaximumCustomerEnteredPrice`, `AvailableStartDateTimeUtc`, `AvailableEndDateTimeUtc`, `IsShipEnabled`, `IsFreeShipping`, `AdditionalShippingCharge`, `Weight`, `Length`, `Width`, `Height`, `RequiresQuote`, `IsTaxExempt`, `TaxCategoryIds`, `ManageInventoryMethod`, `StockQuantity`, `DisplayStockQuantity`, `DisplayStockAvailability`, `MinStockQuantity`, `LowStockActivity`, `NotifyAdminForQuantityBelow`, `BackorderMode`, `AllowBackInStockSubscriptions`, `OrderMinimumQuantity`, `DefaultQuantity`, `OrderPackQuantity`, `OrderMaximumQuantity`, `QuantitySelectorMode`, `TierPrices`, `HasQuantityBasedPricing?`, `UseMultiTierSpread`, `UseInterpolationForTierPricing`, `ShowOrderlineTotal`, `Discounts`, `ExternalIds`, `Attributes`, `DeliveryType`, `CanDownloadAsset?`, `Description`, `AdminComment`.
- `TierPrice` (`Quantity`, `Price`); `ProductVariantDiscount` (`Id`, `Name`); `ExternalId` (`Id`, `PluginName`); `ProductGroup` (`Id`, `Name`); `PriceScript` (`Id`, `Name`).
- `ProductAttribute` — `Id`, `Name`, `Label`, `IsRequired`, `ControlType`, `DisplayOrder`, `HideFromCustomer`, `DisplayLocation`, `ExternalIds`, `AttributeValues`. `ProductAttributeValue` — `Name`, `FriendlyName`, `PriceAdjustment`, `WeightAdjustment`, `IsPreSelected`, `IsDisabled`, `AdjustmentType`, `ExternalIds`, `LengthAdjustment`, `WidthAdjustment`, `HeightAdjustment`.
- Enums: `ManageInventoryMethod` (`DontManageStock`, `ManageStock`, `ManageStockByAttributes`); `LowStockActivity` (`Nothing`, `DisableBuyButton`, `Unpublish`); `BackorderMode` (`NoBackorders`, `AllowQtyBelow0`, `AllowQtyBelow0AndNotifyCustomer`); `AttributeControlType` (`DropdownList = 1`, `RadioList = 2`, `Checkboxes = 3`, `TextBox = 4`, `MultilineTextbox = 10`, `Datepicker = 20`, `FileUpload = 30`, `Info = 40`, `Hidden = 999`); `AttributeDisplayLocation` (`None`, `ProductDetails`, `PostEditor`); `ProductAttributeValuePriceAdjustmentType` (`Percent`, `Absolute`).

### Record.d.ts
Order-recording models used by `Orders.RecordOrder`.
- `RecordOrderModel` — `ExternalOrderId`, `CatfishCustomerId`, `CatfishDeliveryMethod`, `IsPaymentPaid`, `PurchaseOrderNumber`, `CallbackUrl`, `DeliveryAddress`, `BillingAddress`, `OrderLineItems: MSOrderLineItemModel[]`, `CheckoutAttributes`, `ExtraData`, `CustomTags`, `CustomData1`, `RequestContextGroupId?`.
- `MSOrderLineItemModel` — `NopProductId`, `ExternalProductId`, `PdfExternalUrl`, `ProductVariantAttributes`, `PdfHash`, `PdfFile`, `Quantity`, `ExtraData`, `JobId`, `CustomTags`, `CustomData1`, `DeliveryType`.
- `CustomTagsModel` (`CustomTag1`..`CustomTag4`); `RecordOrderKeyValue` (`Key`, `Value`); `DeliveryTypeModel` enum (`DefaultDelivery = 0`, `Print`, `Digital`, `PrintAndDigital`).

### Reporting.d.ts
- `Reporting` — `GetJsonReport(query)`.

### Request.d.ts
- `Request` — `Method`, `Form`, `Query`, `Headers`, `Body`, `Files`, `ClientIpAddress`, `Customer`, `Impersonator`.

### Response.d.ts
- `Response` — `ReturnText(text)`, `ReturnHtml(html)`, `ReturnData(content, contentType, statusCode?)`, `ReturnFile(fileInstance, fileName?, mimeType?)`, `ReturnContent(content, contentType, fileName)`, `Redirect(url, statusCode: 301 | 302)`.

### SavedQuotes.d.ts
- `SavedQuote` — `Id`, `Name`, `CustomerId`, `CreatedByCustomerId`, `CustomReference`, `ProductId`, `Attributes`, `CustomTag`, `Quantity`, `Price`, `JobPrice`, `HideFromCustomer`, `ParentQuoteId`, `Status`, `InfoText`, `SupplierId`, `LifeSpanDays`, `UsageType`, `CreatedOnUtc`, `MaxUsageCount`, `MarkupType`, `MarkupAmount`, `ChildQuotes`, `QuoteMetaData`, `QuoteType`, `UpdatedOnUtc`, `SetExtraData(key, value)`, `GetExtraData(key)`.
- `SavedQuotes` — `FindById`, `StartSearch`, `Create(quote)`, `Update(quote)`, `GetTheActualPrice(quote)`, `BuildValidationErrors(validationErrors)`.
- `SavedQuoteSearch` — `SetPageIndex`, `SetPageSize`, `OrderDirection`, `OrderByColumn`, `WithParentQuoteId`, `ForCustomer`, `CreatedByCustomer`, `OnlyParents`, `SearchTerm`, `InCustomTag`, `InStatus`, `GetAll`.
- Enums: `QuoteStatus` (`Active = 0`, `Inactive = 10`, `Completed = 20`, `Expired = 30`, `Archived = 40`, `Deleted = 60`); `SavedQuoteOrder` (`Id`, `CustomReference`, `CreatedDate`, `Status`, `Amount`, `CustomerId`, `Name`).

### Tools.d.ts
- `ToolsInterface` — `CalculateGuid()`, `IsString`, `IsNumber`, `IsArray`, `IsObject`, `CompareObjects`, `CompareArray`, `Compare`, `Clone`, `MergeObject`, `CSV` (`parse`, `stringify`, `has`, `toCsv`), `XML` (`parse`). `CSVOptions` — `delimiterChar?`, `quoteChar?`, `disableNumberConverstion?`, `reviver?`, `replacer?`.

### UploadLocation.d.ts
- `UploadLocation` — `GetUploadLocationById(id)`, `GetAllUploadLocations()`, `ValidateUploadLocations(hotfolderIds)`.

### Shared/Shared.d.ts
- `PagedList<T>` (+ `declare const PagedList`) — `Data`, `PageIndex`, `PageSize`, `TotalCount`, `TotalPages`, `HasPreviousPage`, `HasNextPage`.
- `KeyValue<TKey, TValue>` (`Key`, `Value`); `ApiError` (`ErrorMessage`, `Location`, `IsBadRequest`); `Result` (`Id`, `Success`, `Errors`); `MsModel` (`IsSuccess`, `Errors`); `MsBaseModel<T>` (extends `MsModel`; `Data`).

### Shared/Logger.d.ts
- `LogLevel` enum — `Error = 1`, `Warning = 2`, `Info = 3`, `Debug = 4`.
- `Logger` / `declare const Logger` — `Log(logLevel, message)`, `LogWithCallback(logLevel, callback)`, `SetLogLevel`, `LogDebug`, `LogInfo`, `LogWarning`, `LogError`.

### Shared/Configuration.d.ts
- `Configuration` / `declare const Configuration` — `ScriptConfig()`, `Parameters()`.

### index.d.ts
- Only `/// <reference path>` lines for every file above; no declarations of its own.

## Related

- [[github-infigo-megascript-types]] — earlier summary note of the same repo.
- [[megascripts-types-documentation]] — the Megascript types documentation note in 04-megaedit.
- [[github-infigo-megaedit-types]] — the sibling MegaEdit scripting types (not covered here).
