---
title: "Infigo REST API — ProductGroup endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, product-group]
relevance: "high"
---

# Infigo API — ProductGroup

## Summary

4 operation(s) tagged `ProductGroup` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /catalog/groups` — List product groups
- `POST /catalog/groups` — Create product group
- `GET /catalog/groups/{id}` — Get product group
- `POST /catalog/groups/{id}` — Update product group

## Endpoints

### `GET /catalog/groups`

**List product groups** — operationId `ProductGroup_ListProductGroups`

This operation returns a list of all product groups paginated available within the system.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `PageIndex` | query | no | `integer` | Zero-based page index for pagination. Default is 0 (first page). |
| `PerPage` | query | no | `integer` | Number of items to return per page. Default returns all items. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiProductGroupInfo`](infigo-api-schemas.md#infigoapiproductgroupinfo)[] | Successfully retrieved product groups |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/groups`

**Create product group** — operationId `ProductGroup_CreateProductGroup`

Created a new product group with provided details.

**Request body**: [`InfigoCreateProductGroupRequest`](infigo-api-schemas.md#infigocreateproductgrouprequest) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Product group was created successfully |
| 400 | [`InfigoApiErrorModel`](infigo-api-schemas.md#infigoapierrormodel) | Validation for provided details failed |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `GET /catalog/groups/{id}`

**Get product group** — operationId `ProductGroup_GetProductGroup`

This operation retrieves detailed information about a product group.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | The unique identifier of the product group to retrieve. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiProductGroupInfo`](infigo-api-schemas.md#infigoapiproductgroupinfo) | Details about product group retrieved successfully |
| 404 | `string` | Product group with provided identifier was not found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/groups/{id}`

**Update product group** — operationId `ProductGroup_UpdateProductGroup`

Update a existing product group with the provided identifier.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | The unique identifier of the product group to update. |

**Request body**: [`InfigoUpdateProductGroupRequest`](infigo-api-schemas.md#infigoupdateproductgrouprequest) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Product group was updated successfully |
| 400 | [`InfigoApiErrorModel`](infigo-api-schemas.md#infigoapierrormodel) | Validation for provided details failed, or no product group with the provided identifier exists. |
| 409 | `string` | Concurrency conflict while updating the product group. Please try again. |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiErrorModel`, `InfigoApiProductGroupInfo`, `InfigoApiResponseObject`, `InfigoCreateProductGroupRequest`, `InfigoUpdateProductGroupRequest`
