---
title: "Infigo REST API — MisExternalRef endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, mis-external-ref]
relevance: "high"
---

# Infigo API — MisExternalRef

## Summary

1 operation(s) tagged `MisExternalRef` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `POST /misexternalref/updateexternalid` — Update external ID

## Endpoints

### `POST /misexternalref/updateexternalid`

**Update external ID** — operationId `MisExternalRef_UpdateExternalId`

This operation updates ExternalId of a MisExternalRef

**Request body**: [`InfigoUpdateMisExternalRefRequest`](infigo-api-schemas.md#infigoupdatemisexternalrefrequest) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string` | ExternalId was updated successfully |
| 400 | [`InfigoApiErrorModel`](infigo-api-schemas.md#infigoapierrormodel) | Validation for provided details failed |
| 404 | `string` | No order line was found for the supplied job id (EntityType JobId). The body is a JSON-encoded string message. |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiErrorModel`, `InfigoUpdateMisExternalRefRequest`
