---
title: "Infigo REST API — Capability endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, capability]
relevance: "high"
---

# Infigo API — Capability

## Summary

1 operation(s) tagged `Capability` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `POST /capability/checkstatus` — Check capability status

## Endpoints

### `POST /capability/checkstatus`

**Check capability status** — operationId `Capability_CheckCapabilityStatus`

Check capability status. Depending on the category, a specific context needs to be passed.

**Request body**: [`InfigoCheckStatusCapabilityRequest`](infigo-api-schemas.md#infigocheckstatuscapabilityrequest) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoCapabilityResponse`](infigo-api-schemas.md#infigocapabilityresponse) | Setting info based on provided context |
| 400 | [`InfigoApiErrorModel`](infigo-api-schemas.md#infigoapierrormodel) | Validation for provided details failed |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiErrorModel`, `InfigoCapabilityResponse`, `InfigoCheckStatusCapabilityRequest`
