---
title: "Infigo REST API — OrderlineItem endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, orderline-item]
relevance: "high"
---

# Infigo API — OrderlineItem

## Summary

17 operation(s) tagged `OrderlineItem` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /orderlineitem/basketitems` — List basket items
- `POST /orderlineitem/createoutputfor` — Create output
- `DELETE /orderlineitem/delete` — Delete order line item
- `POST /orderlineitem/deleteitemstatus/{itemId}` — Delete item status
- `GET /orderlineitem/download` — Download output
- `GET /orderlineitem/downloadsplit` — Download split output
- `GET /orderlineitem/get` — Get order line item
- `GET /orderlineitem/jobticket` — Get job ticket
- `GET /orderlineitem/listorderlineitemids/` — List order lines at print location
- `POST /orderlineitem/reorder` — Reorder order line
- `GET /orderlineitem/savedprojects` — List saved projects
- `GET /orderlineitem/searchbynotes/{notes}` — Search by notes
- `POST /orderlineitem/updatecartitem` — Update cart item
- `POST /orderlineitem/updateitemnotes` — Update item notes (legacy) — **deprecated**
- `POST /orderlineitem/updateitemstatus` — Update item status
- `POST /orderlineitem/updateoutput` — Update output
- `PUT /orderlineitem/v2/notes/` — Update order line note
- 1 of 17 operations are marked deprecated; prefer the non-deprecated / V2 alternative.

## Endpoints

### `GET /orderlineitem/basketitems`

**List basket items** — operationId `OrderlineItem_ListBasketItems`

This operation allows you to obtain a list of order line item IDs that the specified user currently has in their basket.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string(uuid)` | Customer Guid |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string`[] | Basket items ids |
| 400 | `string` | The provided Customer Guid format is incorrect. Please ensure you provide a valid Guid. |
| 404 | `string` | This message indicates that the customer with the provided GUID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /orderlineitem/createoutputfor`

**Create output** — operationId `OrderlineItem_CreateOutput`

Initiates output generation for a specific job. The output can be delivered via callback URL or placed in a hot folder. Supports variable, dynamic, and multipart products. Output creation is queued and processed asynchronously. Use DirectDownload flag to retrieve output directly from Catfish instead of callback delivery. If an identical output creation request is already registered for the job, nothing is queued and the call still succeeds. Related endpoints: Download, JobTicket.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | The Job ID with Prefix is used to identify supported Dynamic and Infigo Products. For example, you may use the prefix **d50** to specify a Job ID. |

**Request body**: [`InfigoOutputCreationRequest`](infigo-api-schemas.md#infigooutputcreationrequest) — content types: `application/json`, `application/xml`

Output creation configuration specifying delivery method (callback URL or hot folder) and download options.

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Output creation has been queued successfully (or an identical request was already queued). |
| 400 | `string` | Invalid request - body is empty or the item is not a product with a working folder. |
| 404 | `string` | If the reference provided in the request is not found, the response should contain a detailed error message. |
| 500 | `string` | Error creating output, neither a hot folder id nor a callback URL was supplied, or the product type is not variable, dynamic or multipart (plain-text reason). |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `DELETE /orderlineitem/delete`

**Delete order line item** — operationId `OrderlineItem_DeleteOrderLineItem`

This action deletes the specified order line item. Please note that only items that have not been ordered yet can be deleted.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | This identifier refers to either a job or a shopping cart item. |

| Status | Returns | Meaning |
|---|---|---|
| 200 |  | Indicates that the orderline item was deleted successfully |
| 404 | `string` | Orderline by provided id was not found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /orderlineitem/deleteitemstatus/{itemId}`

**Delete item status** — operationId `OrderlineItem_DeleteItemStatus`

This action is used to delete a requested job status associated with a job.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `itemId` | path | yes | `string` | Job id |
| `statusId` | query | yes | [`InfigoPrintOrderHistoryStatusTypeEnum`](infigo-api-schemas.md#infigoprintorderhistorystatustypeenum) | Job status to delete Possible values: `0` - Nothing `1` - Creating `2` - InBasket `3` - Ordered `4` - OutputCreationStarted `5` - OutputCreated `6` - OutputCreationFailed `7` - InHotFolder `8` - Printed `9` - Shipped `10` - AwaitingApproval `11` - AwaitingData `12` - AwaitingParts `13` - AwaitingProof `14` - InArtworking `15` - InFinishing `16` - InPacking `17` - InProduction `18` - InReprographics `19` - OnHold `20` - FutureOrder `21` - UnapprovedOrder `22` - Rejected `23` - Approved `24` - RecreationRequested `25` - OutputDownloaded `26` - OutputVerified `27` - SentEmail `28` - SentEmailFailed `29` - SmsDispatched `30` - EmailBounced `31` - EmailBouncedAndPrintJobCreated `32` - PrintJobVersion `33` - NoEmailBounceActionRequired `34` - SmsDispatching `35` - MisNotified `36` - MisFailed `37` - TemplateProductCreated `38` - TemplateProductCreationFailed `39` - ExternalOutputRequested `40` - ExternalOutputJobClosed `41` - ActionRun `42` - MisNotificationRetrigger `43` - CustomStatus `44` - CustomStatusHidden `45` - MisAdditionalActionRequired `46` - ReadyForCollection `47` - MisManifested `48` - CopyToHotFolderFailed `49` - Blocked `50` - ArtworkUploaded `51` - CopyToHotFolderSkipped `52` - MisOrderProcessed `53` - MisAssetsOk `54` - MisAssetsFailed `55` - PartiallyApproved `56` - JobDataDeleted `57` - ValidationFailed `58` - ValidationFinished `59` - MisPartiallyFailed `60` - ApprovalJobUpdated `61` - OutputDelete `62` - MisShipped `63` - MisSkipped `64` - AwaitingFinalize `65` - ShippedQuantity `66` - MisCustomStatus `67` - Cancelled `68` - JobTicketDownloaded `69` - JobTicketVerified `70` - StatusManuallyRemoved |

| Status | Returns | Meaning |
|---|---|---|
| 200 |  | Job status deleted with success |
| 400 | `string` | Validation failed, response will include a list of errors. |
| 404 | `string` | Orderline by provided id was not found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /orderlineitem/download`

**Download output** — operationId `OrderlineItem_DownloadOutput`

This operation enables you to download the output generated for a specific job.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | Job id |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string(binary)` | Download Output PDF |
| 400 | `string` | The item's product type does not support output download (only static, variable, multipart and dynamic products do). |
| 404 | `string` | The job was not found, its output has not been created yet, or the output file is missing. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /orderlineitem/downloadsplit`

**Download split output** — operationId `OrderlineItem_DownloadSplitOutput`

This operation enables you to download the split output files as a ZIP archive for a specific job.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | The Job ID with prefix identifying the product type. Only the following prefixes support page split: **m** (multi-part), **d** (dynamic), **v** (infigo), **s** (static PDF). For example: d50, m12, v7, s100. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string(binary)` | Download Split Output ZIP. |
| 400 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | Invalid job ID format. |
| 404 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | Orderline by provided id was not found |
| 422 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | The split download could not be processed. |
| 500 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | An unexpected error occurred; the detail includes a log reference. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `GET /orderlineitem/get`

**Get order line item** — operationId `OrderlineItem_GetOrderLineItem`

This operation allows you to obtain specific details for a particular order line item.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | This identifier refers to either a job or a shopping cart item. |
| `includeExtraData` | query | no | `boolean` | When true, the response includes the extra data held against the order line. Defaults to false, in which case no extra data is returned. |
| `extraDataRegexFilter` | query | no | `string` | Optional regular expression applied to extra data keys; only entries whose key matches are returned. Ignored unless includeExtraData is true. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoOrderlineItem`](infigo-api-schemas.md#infigoorderlineitem) | The order line item, or null when no order line item or basket item matches the id. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /orderlineitem/jobticket`

**Get job ticket** — operationId `OrderlineItem_GetJobTicket`

This operation allows you to obtain the ticket associated with a specific job.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | Job id |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string(binary)` | Job ticket PDF |
| 404 | `string` | Orderline by provided id was not found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /orderlineitem/listorderlineitemids/`

**List order lines at print location** — operationId `OrderlineItem_ListOrderLinesAtPrintLocation`

Retrieves a list of order line item IDs at the print location associated with the current API token. Filters by product type (Variable, MultiPart, Static, Dynamic). Print location is determined by the API authentication token. Use this endpoint for print queue management and production workflow integration. Related endpoints: Get, UpdateItemStatus.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `itemType` | query | yes | [`InfigoOrderlineItemItemType`](infigo-api-schemas.md#infigoorderlineitemitemtype) | Product type to filter by. Options: Variable (v), MultiPart (m), Static (s), Dynamic (d). Normal (n) is accepted but always returns an empty list. Possible values: `10` - Normal - Standard e-commerce product without editor customization. `20` - Variable - Variable data product allowing customer personalization via the editor. `30` - Static - Static PDF product with fixed, non-editable design. `40` - MultiPart - Multi-part product containing multiple components or documents. `50` - Dynamic - Dynamic product with programmatically generated content. `70` - Symphony - Symphony integration product for external workflow processing. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string`[] | Array of job IDs matching the specified item type at the print location. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /orderlineitem/reorder`

**Reorder order line** — operationId `OrderlineItem_ReorderOrderLine`

This action duplicates an existing order line item and adds it to the current basket. It does not automatically place an order. An id that is not in the prefixed job id format is ignored and the call succeeds without adding anything.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | Order line item id with its type prefix (n, s, v, m, d or y), e.g. v123. |

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Indicates that the order has been successfully added to the basket. |
| 400 | `string` | The order line item cannot be reordered (plain-text reason). |
| 404 | `string` | If the reference provided in the request is not found, the response should contain a detailed error message. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /orderlineitem/savedprojects`

**List saved projects** — operationId `OrderlineItem_ListSavedProjects`

This operation allows you to retrieve a list of order line item IDs that the specified user has saved for future editing.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string(uuid)` | Customer Guid |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string`[] | Saved project order line item ids |
| 400 | `string` | The provided Customer Guid format is incorrect. Please ensure you provide a valid Guid. |
| 404 | `string` | This message indicates that the customer with the provided GUID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /orderlineitem/searchbynotes/{notes}`

**Search by notes** — operationId `OrderlineItem_SearchByNotes`

This operation allows you to search for order line items based on their associated notes. The search can be performed as either an exact match (default) or a contains match, depending on the specified criteria. Results are not paginated.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `notes` | path | yes | `string` | The notes text to search for. An empty value returns an empty list. |
| `exact` | query | no | `boolean` | If enabled, this will execute an exact search; otherwise, it will perform a partial match. Defaults to true (exact match). |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoOrderlineItem`](infigo-api-schemas.md#infigoorderlineitem)[] | These are the order line items that meet the specified criteria (empty when notes is empty or nothing matches). |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /orderlineitem/updatecartitem`

**Update cart item** — operationId `OrderlineItem_UpdateCartItem`

This action allows you to modify the quantity of a specific order line item. Please note that this is only valid if the item has not been ordered yet. Setting the quantity to 0 will result in the item's deletion.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | Shopping cart item id |
| `quantity` | query | yes | `integer` | New quantity |

| Status | Returns | Meaning |
|---|---|---|
| 200 |  | Indicates that the orderline item quantity was updated successfully (or the item was deleted when quantity is 0) |
| 404 | `string` | Orderline by provided id was not found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /orderlineitem/updateitemnotes` *(deprecated)*

**Update item notes (legacy)** — operationId `OrderlineItem_UpdateItemNotesLegacy`

This action allows you to update the notes for an order line item. This operation is only possible once the order line item has been ordered.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | Job id |

**Request body** (required): `string` — content types: `application/json`

The new notes to store against this order line item, sent as a JSON string literal in the body (e.g. "Deliver to reception").

| Status | Returns | Meaning |
|---|---|---|
| 200 |  | Indicates that the orderline item was updated successfully |
| 404 | `string` | Orderline by provided id was not found |
| 409 | `string` | The order line item has not been ordered yet. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /orderlineitem/updateitemstatus`

**Update item status** — operationId `OrderlineItem_UpdateItemStatus`

Updates the production status of an order line item. Use this endpoint to track job progress through production workflow stages (e.g., InArtworking, InProduction, InFinishing, Shipped). Only applicable to ordered items - basket items cannot have status updates. Status changes are recorded in the print order history for audit and tracking purposes. Related endpoints: Get, DeleteItemStatus.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | Job id |
| `newStatus` | query | yes | [`InfigoItemStatusUpdate`](infigo-api-schemas.md#infigoitemstatusupdate) | New production status. Options include: OutputVerified, Shipped, OnHold, Printed, InReprographics, InProduction, InPacking, InFinishing, InArtworking, AwaitingProof, AwaitingParts, AwaitingData, ReadyForCollection, Blocked, MisOrderProcessed, MisAssetsOk, MisAssetsFailed, Cancelled. Possible values: `8` - Printed - Item has been printed. `9` - Shipped - Item has been shipped to customer. `11` - AwaitingData - Waiting for additional data or information. `12` - AwaitingParts - Waiting for required parts or materials. `13` - AwaitingProof - Awaiting customer proof approval. `14` - InArtworking - Item in artworking for design modifications. `15` - InFinishing - Item in finishing (binding, laminating, etc.). `16` - InPacking - Item being packed for shipping. `17` - InProduction - Item in production/manufacturing. `18` - InReprographics - Item in reprographics processing. `19` - OnHold - Item on hold pending issue resolution. `26` - OutputVerified - Output verified and ready for production. `46` - ReadyForCollection - Ready for customer collection (pickup orders). `49` - Blocked - Blocked due to error requiring attention. `51` - MisOrderProcessed - MIS has processed the order. `52` - MisAssetsOk - MIS confirmed assets are valid. `53` - MisAssetsFailed - MIS reported asset failure. `73` - Cancelled - Item cancelled; will not be fulfilled. |

| Status | Returns | Meaning |
|---|---|---|
| 200 |  | Order line item status updated successfully. |
| 404 | `string` | Orderline by provided id was not found |
| 409 | `string` | Item not yet ordered or invalid status transition. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /orderlineitem/updateoutput`

**Update output** — operationId `OrderlineItem_UpdateOutput`

This operation allows you to update the output for a specific job.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | Job id |

**Request body**: `object` — content types: `multipart/form-data`

| Status | Returns | Meaning |
|---|---|---|
| 200 |  | Output was updated |
| 400 | `string` | The output update failed |
| 404 | `string` | Orderline by provided id was not found |
| 406 | `string` | Request is not properly formatted |
| 415 | `string` | Provide file if not of pdf type |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `PUT /orderlineitem/v2/notes/`

**Update order line note** — operationId `OrderlineItem_UpdateOrderLineNote`

This action allows you to update the notes of an order line item. Please note that this operation is only possible once the order line item has been ordered.

**Request body** (required): [`InfigoUpdateNotesRequest`](infigo-api-schemas.md#infigoupdatenotesrequest) — content types: `application/json`, `application/xml`

The job id of the order line item and the new notes to store against it.

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Indicates that the orderline item was updated successfully |
| 400 | [`InfigoApiNotFoundErrorResponse`](infigo-api-schemas.md#infigoapinotfounderrorresponse) | The request body is missing or cannot be read, or JobId is missing (JSON error object). A body that is not valid JSON gets a JSON object with Success false and a Message. |
| 404 | [`InfigoApiNotFoundErrorResponse`](infigo-api-schemas.md#infigoapinotfounderrorresponse) | The order line item was not found or has not been ordered yet (JSON error object). |
| 415 | [`InfigoApiNotFoundErrorResponse`](infigo-api-schemas.md#infigoapinotfounderrorresponse) | The request body is not sent as JSON (Content-Type: application/json). |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiNotFoundErrorResponse`, `InfigoItemStatusUpdate`, `InfigoOrderlineItem`, `InfigoOrderlineItemItemType`, `InfigoOutputCreationRequest`, `InfigoPrintOrderHistoryStatusTypeEnum`, `InfigoProblemDetailsV2`, `InfigoUpdateNotesRequest`
