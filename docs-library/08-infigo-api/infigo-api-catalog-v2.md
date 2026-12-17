---
title: "Infigo REST API — CatalogV2 endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, catalog-v2]
relevance: "high"
---

# Infigo API — CatalogV2

## Summary

7 operation(s) tagged `CatalogV2` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /catalog/v2/product` — List products
- `POST /catalog/v2/product/create` — Create product
- `POST /catalog/v2/product/getprice` — Get price
- `POST /catalog/v2/product/update/{id}` — Update product
- `PATCH /catalog/v2/product/update/{id}` — Patch product
- `GET /catalog/v2/product/{id}` — Get product
- `POST /catalog/v2/product/{id}/artifact` — Upload artifact for a product

## Endpoints

### `GET /catalog/v2/product`

**List products** — operationId `CatalogV2_ListProducts`

Returns a paginated list of products from the catalog. Supports filtering by category and publication status. This V2 endpoint returns enhanced product information including additional metadata compared to the V1 ProductList endpoint. Results can be customized with thumbnail and preview image sizes. Use pagination parameters to efficiently handle large catalogs. Related endpoints: ProductDetails, CreateProduct, UpdateProduct.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `PageIndex` | query | no | `integer` | Zero-based page index for pagination. Default is 0 (first page). |
| `PerPage` | query | no | `integer` | Number of items to return per page. Default returns all items. |
| `CategoryId` | query | no | `integer` | Filter products by category ID. Only products in the specified category will be returned. |
| `ThumbnailSize` | query | no | `integer` | Requested size (in pixels) for product thumbnail images. The system will generate or retrieve thumbnails at this dimension. |
| `PreviewSize` | query | no | `integer` | Requested size (in pixels) for product preview images. The system will generate or retrieve preview images at this dimension. |
| `Published` | query | no | `boolean` | Filter by publication status. When true, returns only published products. When false, returns only unpublished products. When null, returns all products regardless of publication status. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoProductInfoV2`](infigo-api-schemas.md#infigoproductinfov2)[] | Successfully retrieved products with full details including images and attributes. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/v2/product/create`

**Create product** — operationId `CatalogV2_CreateProduct`

Creates a new product in the catalog using the V2 API format. This endpoint provides enhanced product creation capabilities with improved validation and response models. Supports setting all product properties including pricing, inventory, categories, attributes, and tier pricing in a single request. The response includes the created product ID for subsequent operations. Related endpoints: UpdateProduct, ProductDetails, GetAll.

**Request body**: [`InfigoCreateProductRequestV2`](infigo-api-schemas.md#infigocreateproductrequestv2) — content types: `application/json`, `application/xml`

V2 product creation request with all product details. Includes validation for required fields.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoCreateProductInfoV2`](infigo-api-schemas.md#infigocreateproductinfov2) | The product was successfully created, and the product ID will be provided in the response. |
| 400 | `string` | Validation failed. The body is either a JSON ApiResponseObject listing the validation errors, or a plain-text message (e.g. an invalid PricingScript reference). |
| 404 | `string` | If the reference provided in the request is not found, the response should contain a detailed error message. |
| 415 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | The request body is not sent as JSON (Content-Type: application/json). |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/v2/product/getprice`

**Get price** — operationId `CatalogV2_GetPrice`

Returns the product page unit price of a product for up to 10 quantities and an attribute selection, without creating a cart line or an order. Prices are for the API customer in the working currency. A missing body, or no or more than 10 quantities, is refused with 400 and no quantity is priced. Otherwise Success is false when ContextInfo.ErrorList has any error. An unknown product is answered with 404; an invalid attribute selection gives a null Price for every quantity; a zero quantity, a quantity outside the product minimum or maximum, or one whose pricing script returns no price, gets a null Price; a pricing script that returns a price and raises errors keeps that price. Quantity errors are named Quantities[index] and start with the quantity. Attribute and quantity errors use the record order codes. Related endpoints: RecordOrder, ValidatePrePlaceOrder.

**Request body**: [`InfigoApiGetPriceRequest`](infigo-api-schemas.md#infigoapigetpricerequest) — content types: `application/json`, `application/xml`

The product, attribute selection and quantities to price.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiGetPriceResponse`](infigo-api-schemas.md#infigoapigetpriceresponse) | One price per distinct quantity, null where it could not be priced; Success is false and ContextInfo.ErrorList lists the errors when there are any. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 404 | [`InfigoApiGetPriceResponse`](infigo-api-schemas.md#infigoapigetpriceresponse) | No product was found by the supplied NopProductId or ProductSku; Success is false, ContextInfo.ErrorList names it and every Price is null. |
| 415 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | The request body is not sent as JSON (Content-Type: application/json). |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/v2/product/update/{id}`

**Update product** — operationId `CatalogV2_UpdateProduct`

Updates an existing product in the catalog using the V2 API format. Supports both PUT and POST methods for flexibility. The product ID can be specified either in the URL path (recommended for RESTful clients) or in the request body. Only fields provided in the request will be updated - omitted fields retain their current values. A payload returned by ProductDetails can be sent back unchanged; a Price equal to the price ProductDetails returns leaves the stored price unchanged. Related endpoints: CreateProduct, ProductDetails, GetAll.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Product ID to update. Takes precedence over ProductId in the request body if both are provided. |

**Request body**: [`InfigoUpdateProductRequestV2`](infigo-api-schemas.md#infigoupdateproductrequestv2) — content types: `application/json`, `application/xml`

V2 product update request containing the fields to modify. ProductId can be specified here if not in URL.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoUpdateProductInfoV2`](infigo-api-schemas.md#infigoupdateproductinfov2) | The product was successfully updated, and the product ID will be provided in the response. |
| 400 | `string` | Validation failed. The body is either a JSON ApiResponseObject listing the validation errors, or a plain-text message (e.g. an invalid PricingScript reference). |
| 404 | `string` | If the reference provided in the request is not found, the response should contain a detailed error message. |
| 415 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | The request body is not sent as JSON (Content-Type: application/json). |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `PATCH /catalog/v2/product/update/{id}`

**Patch product** — operationId `CatalogV2_PatchProduct`

Partially updates a product. The Content-Type selects the patch format; both work on the product as ProductDetails returns it, so paths and field names match the GET response. application/json-patch+json (JSON Patch, RFC 6902): a list of add, remove, replace, move, copy and test operations with JSON Pointer paths; use it to change or add one item of a list, e.g. replace /SpecificationAttributes/2/AttributeOption or add to /SpecificationAttributes/-. application/merge-patch+json (JSON Merge Patch, RFC 7396): a partial product object; only the supplied fields change, null clears an optional field, and a supplied array replaces the whole list (sending SpecificationAttributes replaces every specification attribute). Specification attribute values must match the attribute's options unless the product already uses free text for it or the attribute has no options. The patched product goes through the same validation as UpdateProduct and is saved in one transaction: any failure changes nothing. Related endpoints: ProductDetails, UpdateProduct.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | ID of the product to update. |

**Request body** (required): [`InfigoJsonPatchOperation`](infigo-api-schemas.md#infigojsonpatchoperation)[] — content types: `application/json-patch+json`, `application/merge-patch+json`

The patch document, in the format named by the Content-Type header.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoUpdateProductInfoV2`](infigo-api-schemas.md#infigoupdateproductinfov2) | The product was updated; the product ID is returned. |
| 400 | `string` | The patch is malformed, targets a path that does not exist, changes a top-level read-only field, clears a required field or a list that cannot be emptied, or the patched product fails validation. Nothing was changed. Read-only members inside list items (e.g. ids, attribute descriptions) are ignored. |
| 404 | `string` | No product was found by the supplied product id. |
| 409 | `string` | A JSON Patch test operation failed, or the product was changed by another request while the patch was applied. Nothing was changed. |
| 415 | `string` | The Content-Type is not a supported patch format; the Accept-Patch response header lists the supported ones. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /catalog/v2/product/{id}`

**Get product** — operationId `CatalogV2_GetProduct`

Get detailed information for a product within the system

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Product id |
| `thumbnailSize` | query | no | `integer` | Optional width of the thumbnail image |
| `previewSize` | query | no | `integer` | Optional width of the preview image |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoProductInfoV2`](infigo-api-schemas.md#infigoproductinfov2) | Product details |
| 404 | `string` | No product was found by supplied product id |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/v2/product/{id}/artifact`

**Upload artifact for a product** — operationId `CatalogV2_UploadArtifact`

Uploads an artifact file (e.g. MEX) to an existing Dynamic (MegaEdit) product. The import is processed asynchronously — use the returned ActionId to poll job status.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | The ID of the Dynamic product to upload the artifact to. |
| `updateProductImage` | query | no | `boolean` | Whether to update the product's preview image from the uploaded artifact. |

**Request body**: `object` — content types: `multipart/form-data`

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoBaseResponseModel_1_UploadMexResponseV2`](infigo-api-schemas.md#infigobaseresponsemodel_1_uploadmexresponsev2) | Artifact import job queued successfully. |
| 400 | [`InfigoBaseResponseModel_1_UploadMexResponseV2`](infigo-api-schemas.md#infigobaseresponsemodel_1_uploadmexresponsev2) | MegaEdit is not enabled, or the product is not of Dynamic type. |
| 404 | `string` | If the reference provided in the request is not found, the response should contain a detailed error message. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiGetPriceRequest`, `InfigoApiGetPriceResponse`, `InfigoApiResponseObject`, `InfigoBaseResponseModel_1_UploadMexResponseV2`, `InfigoCreateProductInfoV2`, `InfigoCreateProductRequestV2`, `InfigoJsonPatchOperation`, `InfigoProductInfoV2`, `InfigoUpdateProductInfoV2`, `InfigoUpdateProductRequestV2`
