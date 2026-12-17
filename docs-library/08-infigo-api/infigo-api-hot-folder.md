---
title: "Infigo REST API — HotFolder endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, hot-folder]
relevance: "high"
---

# Infigo API — HotFolder

## Summary

2 operation(s) tagged `HotFolder` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /hotfolder` — List hot folders
- `GET /hotfolder/{id}` — List hot folders by print location

## Endpoints

### `GET /hotfolder`

**List hot folders** — operationId `HotFolder_ListHotFolders`

This operation retrieves a list of all active hotfolders that are marked to be visible via the API.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoHotFolder`](infigo-api-schemas.md#infigohotfolder)[] | All active, API-visible hotfolders. |
| 404 | `string` | No active hotfolders visible via the API were found. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /hotfolder/{id}`

**List hot folders by print location** — operationId `HotFolder_ListHotFoldersByPrintLocation`

This operation retrieves the active hotfolders that are visible via the API for a specific print location id.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `string` | The numeric (integer) print location id, e.g. "3". A non-integer value is rejected with 403. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoHotFolder`](infigo-api-schemas.md#infigohotfolder)[] | The active, API-visible hotfolders of the print location. |
| 404 | `string` | This signifies that there are no active hotfolders available for the requested print location. |
| 403 | `string` | Either authentication failed or the provided print location id is not a valid integer. |
| 401 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoHotFolder`
