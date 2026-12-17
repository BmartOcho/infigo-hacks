---
title: "Infigo REST API — Quote endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, quote]
relevance: "high"
---

# Infigo API — Quote

## Summary

5 operation(s) tagged `Quote` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /quote/bycustomer` — List quote IDs by customer
- `POST /quote/create` — Create quote
- `POST /quote/update` — Update quote
- `GET /quote/{quoteId}` — Get quote
- `POST /quote/{quoteId}/delete` — Delete quote

## Endpoints

### `GET /quote/bycustomer`

**List quote IDs by customer** — operationId `Quote_ListQuoteIdsByCustomer`

This operation allows you to retrieve a list of quote IDs attached to a customer. Note: pagination is not supported

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `customerId` | query | yes | `string` | The customer identifier, passed in the query string. It can be the customer's numeric `Id`, `Guid`, `Username` or `Email`. |
| `isHiddenInclude` | query | yes | `boolean` | Whether quotes hidden from the customer are included in the returned list. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoQuoteIdsApiResponse`](infigo-api-schemas.md#infigoquoteidsapiresponse) | CatfishQuoteIds lists the customer's quote ids (empty when the customer has none). |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Customer with the supplied identifier was not found, or an unexpected server error occurred. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /quote/create`

**Create quote** — operationId `Quote_CreateQuote`

This action allows the creation of a quote on behalf of a customer for a valid product. The generated quote can be used as a reference for future orders.

**Request body**: [`InfigoApiQuoteCreate`](infigo-api-schemas.md#infigoapiquotecreate) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoCreateQuoteApiResponse`](infigo-api-schemas.md#infigocreatequoteapiresponse) | Quote created successfully. CatfishQuoteId holds the new quote id, or CatfishQuoteIds when clones were requested. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed or an unexpected server error occurred; the response lists the errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /quote/update`

**Update quote** — operationId `Quote_UpdateQuote`

This action is used to update an existing quote for a customer.

**Request body**: [`InfigoApiQuoteEdit`](infigo-api-schemas.md#infigoapiquoteedit) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Quote updated successfully |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, the quote was not found, or an unexpected server error occurred; the response lists the errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /quote/{quoteId}`

**Get quote** — operationId `Quote_GetQuote`

Retrieves detailed information about a specific quote by its unique identifier. Returns the quote's line items, pricing, customer information, and current status.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `quoteId` | path | yes | `integer` | The unique identifier of the quote to retrieve. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiGetQuote`](infigo-api-schemas.md#infigoapigetquote) | The quote details. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Quote with supplied Id was not found, or an unexpected server error occurred. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /quote/{quoteId}/delete`

**Delete quote** — operationId `Quote_DeleteQuote`

Permanently deletes a quote by its unique identifier. The quote cannot be deleted if it is currently associated with any shopping cart items.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `quoteId` | path | yes | `integer` | The unique identifier of the quote to delete. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | The quote was deleted. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | The quote was not found, is used by a shopping cart item, or an unexpected server error occurred; the response lists the errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiGetQuote`, `InfigoApiQuoteCreate`, `InfigoApiQuoteEdit`, `InfigoApiResponseObject`, `InfigoCreateQuoteApiResponse`, `InfigoQuoteIdsApiResponse`
