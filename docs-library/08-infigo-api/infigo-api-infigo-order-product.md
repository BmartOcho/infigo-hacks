---
title: "Infigo REST API — InfigoOrderProduct endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, infigo-order-product]
relevance: "high"
---

# Infigo API — InfigoOrderProduct

## Summary

1 operation(s) tagged `InfigoOrderProduct` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `POST /infigoorderproduct/updatestatus` — Update order product status

## Endpoints

### `POST /infigoorderproduct/updatestatus`

**Update order product status** — operationId `InfigoOrderProduct_UpdateOrderProductStatus`

This operation allows you to update the status of an InfigoOrderProduct record by specifying its ID. JobType selects the product type (v, s, m, d, or g for a Symphony item group, which only records OutputDownloaded); any other JobType, or a status the product type does not record, is a no-op that still returns 204.

**Request body**: [`InfigoOrderProduct`](infigo-api-schemas.md#infigoorderproduct) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Status update successful |
| 404 | `string` | The status could not be updated (e.g. the record with the given id was not found). |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoOrderProduct`
