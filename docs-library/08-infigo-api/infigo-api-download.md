---
title: "Infigo REST API — Download endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, download]
relevance: "high"
---

# Infigo API — Download

## Summary

1 operation(s) tagged `Download` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /download` — Download file

## Endpoints

### `GET /download`

**Download file** — operationId `Download_DownloadFile`

This operation returns the download location based on the provided ID.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | Download Id (Guid) |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string(binary)` | File download |
| 404 | `string` | Indicates that the requested download location could not be found in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: 
