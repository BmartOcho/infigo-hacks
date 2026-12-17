---
title: "Infigo REST API — StorageFolder endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, storage-folder]
relevance: "high"
---

# Infigo API — StorageFolder

## Summary

1 operation(s) tagged `StorageFolder` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /storagefolder` — Get storage folder

## Endpoints

### `GET /storagefolder`

**Get storage folder** — operationId `StorageFolder_GetStorageFolder`

Will return the first type of a storage folder found. API Auth Token is required.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | [`InfigoStorageFolderTypeString`](infigo-api-schemas.md#infigostoragefoldertypestring) | Type of storage folder |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoStorageFolder`](infigo-api-schemas.md#infigostoragefolder) | Returns storage folder details |
| 404 | `string` | The type is not a valid storage folder type, or no storage folder of that type exists. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoStorageFolder`, `InfigoStorageFolderTypeString`
