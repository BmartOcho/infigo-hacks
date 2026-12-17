---
title: "Infigo REST API — Order endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, order]
relevance: "high"
---

# Infigo API — Order

## Summary

14 operation(s) tagged `Order` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /order/detail/{id}` — Get order
- `POST /order/importhistoricalorder` — Import historical order
- `GET /order/invoice/{id}` — Get invoice
- `GET /order/list/` — Search orders
- `GET /order/list/{id}` — List order IDs by customer
- `POST /order/orderstatus/{id}` — Update order status
- `POST /order/pdfpackagingslip/{id}` — Get packing slip PDF
- `POST /order/placeorder` — Place order
- `POST /order/preorder` — Validate pre-place order
- `POST /order/recordorder` — Record order
- `POST /order/reorder/{id}` — Reorder
- `POST /order/setcostcode/{id}` — Set Cost Code
- `POST /order/setpurchaseordernumber/{id}` — Set purchase order number
- `POST /order/settrackingnumber/{id}` — Set tracking number

## Endpoints

### `GET /order/detail/{id}`

**Get order** — operationId `Order_GetOrder`

Retrieve order details by id

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Order id |
| `includeExtraData` | query | no | `boolean` | When true, the response includes the order-level extra data (order line extra data is available from the order line item endpoint). Defaults to false, in which case no extra data is returned. |
| `extraDataRegexFilter` | query | no | `string` | Optional regular expression applied to extra data keys; only entries whose key matches are returned. Ignored unless includeExtraData is true. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoOrderItem`](infigo-api-schemas.md#infigoorderitem) | Order details |
| 404 | `string` | Indicates that the order with the provided ID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /order/importhistoricalorder`

**Import historical order** — operationId `Order_ImportHistoricalOrder`

Imports a single historical (back-dated) order. Unlike RecordOrder this persists the supplied CreatedOnUtc and financial values verbatim, accepts only StaticPDF and Nop product lines, and produces no customer email, MIS push, RabbitMQ publish, entity event or stock adjustment. Re-importing the same ExternalOrderId returns the existing order (AlreadyImported) without creating a duplicate. Related endpoints: RecordOrder.

**Request body**: [`InfigoApiHistoricalOrder`](infigo-api-schemas.md#infigoapihistoricalorder) — content types: `application/json`, `application/xml`

Historical order specification including customer, back-dated CreatedOnUtc, verbatim financials, addresses and StaticPDF/Nop line items.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoImportHistoricalOrderApiResponse`](infigo-api-schemas.md#infigoimporthistoricalorderapiresponse) | Order imported (or already imported). Response includes CatfishOrderId, AlreadyImported, OrderGuid and any non-blocking warnings. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /order/invoice/{id}`

**Get invoice** — operationId `Order_GetInvoice`

This operation allows you to obtain the invoice for a specific order.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Order id |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string(binary)` | Invoice PDF |
| 404 | `string` | Indicates that the order with the provided ID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /order/list/`

**Search orders** — operationId `Order_SearchOrders`

Retrieves a list of all order IDs in the system. Supports filtering by order status and date range. Use this endpoint for order management dashboards, reporting, or batch processing workflows. Related endpoints: Detail, ListByCustomer.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `filterByStatus` | query | no | [`InfigoOrderStatus`](infigo-api-schemas.md#infigoorderstatus) | Filter orders by status. Options: Open (not complete/cancelled), Paid, Shipped, Delivered, Complete, Cancelled. Omit to return orders of every status. Possible values: `10` - Open - Order created but payment not yet received. `20` - Paid - Payment received and confirmed. `30` - Shipped - Order has been shipped to the customer. `40` - Complete - Order fully processed and closed. `50` - Cancelled - Order was cancelled before completion. `60` - Delivered - Order delivered to the customer. |
| `orderedAfter` | query | no | `string(date-time)` | Return only orders placed after this UTC datetime. Format: ISO 8601. |
| `orderedBefore` | query | no | `string(date-time)` | Return only orders placed before this UTC datetime. Format: ISO 8601. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `integer`[] | Array of order IDs matching the filter criteria. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /order/list/{id}`

**List order IDs by customer** — operationId `Order_ListOrderIdsByCustomer`

This operation allows you to obtain a list of order IDs associated with the specified user.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `string(uuid)` | Customer guid |
| `filterByStatus` | query | no | [`InfigoOrderStatus`](infigo-api-schemas.md#infigoorderstatus) | Optional order status filter. Omit to return orders of every status. Possible values: `10` - Open - Order created but payment not yet received. `20` - Paid - Payment received and confirmed. `30` - Shipped - Order has been shipped to the customer. `40` - Complete - Order fully processed and closed. `50` - Cancelled - Order was cancelled before completion. `60` - Delivered - Order delivered to the customer. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `integer`[] | Order ids |
| 404 | `string` | This message indicates that the customer with the provided GUID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /order/orderstatus/{id}`

**Update order status** — operationId `Order_UpdateOrderStatus`

This operation allows you to update the status of an order. Supported target statuses: Paid, Shipped, Delivered, Complete, Cancelled. If the order's current state does not allow the requested transition (e.g. it is already cancelled), nothing is changed and the call still succeeds with 204.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Order id |
| `newStatus` | query | yes | [`InfigoOrderStatus`](infigo-api-schemas.md#infigoorderstatus) | New status of the order Possible values: `10` - Open - Order created but payment not yet received. `20` - Paid - Payment received and confirmed. `30` - Shipped - Order has been shipped to the customer. `40` - Complete - Order fully processed and closed. `50` - Cancelled - Order was cancelled before completion. `60` - Delivered - Order delivered to the customer. |

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Indicates that order was successful updated in Infigo |
| 400 | `string` | Shipping the order failed (newStatus Shipped); the plain-text body lists the shipping errors. |
| 403 | `string` | The requested status cannot be set through the API (Open, or a value that is not a defined status); plain-text body "Invalid new order status {newStatus}". Also returned when authorization fails. |
| 404 | `string` | Indicates that the order with the provided ID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /order/pdfpackagingslip/{id}`

**Get packing slip PDF** — operationId `Order_GetPackingSlipPdf`

This operation allows you to obtain the PDF packaging slip for a specific order.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | The unique identifier of the order to generate a packaging slip for. |

**Request body**: [`InfigoKeyValuePair_2_String_String`](infigo-api-schemas.md#infigokeyvaluepair_2_string_string)[] — content types: `application/json`, `application/xml`

This option allows you to enforce the template to populate details from a defined collection, where the key corresponds to the field names. If not enforced, the template will fill details based on the specified order.

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string(binary)` | PDF packaging slip |
| 404 | `string` | Indicates that the order with the provided ID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /order/placeorder`

**Place order** — operationId `Order_PlaceOrder`

This action initiates the placement of a new order. All items in the current shopping basket of the user will be included in the order. Optionally, you can specify a shipping and billing address, as well as a shipping method, to be used for this order.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string(uuid)` | Customer guid |

**Request body**: [`InfigoPlaceOrderHelper`](infigo-api-schemas.md#infigoplaceorderhelper) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | `integer` | The order has been successfully created; the body is the id of the new order. |
| 403 | `string` | This message indicates that there are no items in the basket for the requested user. |
| 404 | `string` | Indicates that the requested customer could not be found in the system. |
| 409 | `string` | The order could not be placed; the plain-text body lists the placement errors. |
| 401 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /order/preorder`

**Validate pre-place order** — operationId `Order_ValidatePrePlaceOrder`

Validates an order request before submission without actually creating the order. Use this endpoint to verify that all order details are correct, products are available, shipping methods are valid, and attribute configurations are valid. This prevents failed order submissions and provides detailed error messages for any issues found. Recommended for complex integrations to validate orders before calling RecordOrder. Related endpoints: RecordOrder.

**Request body**: [`InfigoApiRecordOrder`](infigo-api-schemas.md#infigoapirecordorder) — content types: `application/json`, `application/xml`

Order specification to validate. Uses the same format as RecordOrder.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Order validation passed - the order can be safely submitted via RecordOrder. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /order/recordorder`

**Record order** — operationId `Order_RecordOrder`

Creates and submits a complete order in a single API call. This is the primary endpoint for external system integrations that need to place orders programmatically (ERP, MIS, e-commerce platforms). Supports full order specification including customer details, line items with products and customizations, addresses, payment information, and shipping method. For complex integrations, use ValidatePrePlaceOrder first to validate the order before submission. Related endpoints: ValidatePrePlaceOrder, Detail, Invoice.

**Request body**: [`InfigoApiRecordOrder`](infigo-api-schemas.md#infigoapirecordorder) — content types: `application/json`, `application/xml`

Complete order specification including customer, line items, addresses, payment, and shipping details.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoRecordOrderApiResponse`](infigo-api-schemas.md#infigorecordorderapiresponse) | CreateNow: the order was created; CatfishOrderId holds its id. ValidateAndCreate: the request was accepted; ActionId is returned. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /order/reorder/{id}`

**Reorder** — operationId `Order_Reorder`

Recreates an existing order by adding all of its items to the customer's shopping basket. This does not immediately place a new order - items are added to the basket for review and checkout. Useful for repeat orders or order duplication scenarios. The original order remains unchanged. Related endpoints: PlaceOrder, Detail.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | The ID of the existing order to recreate. Use List or ListByCustomer to find order IDs. |
| `customerId` | query | no | `integer` | Optional customer ID to place the reorder for. If not specified, uses the original order's customer. Allows placing repeat orders for different customers. |

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Order items have been successfully added to the basket. Customer can proceed to checkout. |
| 400 | `string` | Order cannot be reordered under the store's reorder rules, e.g. because a job's output file has been replaced (plain-text reason). |
| 404 | `string` | Indicates that the order with the provided ID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /order/setcostcode/{id}`

**Set Cost Code** — operationId `Order_SetCostCode`

This operation allows you to modify the optional cost code associated with a specific order ID. The value replaces the cost code selected during checkout; send an empty value to remove it.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Order id |
| `costCode` | query | no | `string` | The new cost code. Leave empty to remove it |

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Indicates that order was successful updated in Infigo |
| 400 | `string` | The cost code exceeds the maximum allowed length |
| 404 | `string` | Indicates that the order with the provided ID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /order/setpurchaseordernumber/{id}`

**Set purchase order number** — operationId `Order_SetPurchaseOrderNumber`

This operation allows you to modify the optional purchase order number associated with a specific order ID.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Order id |
| `purchaseOrderNumber` | query | yes | `string` | The new purchase order number |

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Indicates that order was successful updated in Infigo |
| 404 | `string` | Indicates that the order with the provided ID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /order/settrackingnumber/{id}`

**Set tracking number** — operationId `Order_SetTrackingNumber`

This operation allows you to update the tracking number ID for a specific order.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Order id |
| `trackingNumber` | query | no | `string` | New tracking number |

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Indicates that order was successful updated in Infigo |
| 404 | `string` | Indicates that the order with the provided ID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiHistoricalOrder`, `InfigoApiRecordOrder`, `InfigoApiResponseObject`, `InfigoImportHistoricalOrderApiResponse`, `InfigoKeyValuePair_2_String_String`, `InfigoOrderItem`, `InfigoOrderStatus`, `InfigoPlaceOrderHelper`, `InfigoRecordOrderApiResponse`
