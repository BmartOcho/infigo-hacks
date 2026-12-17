---
title: "Infigo REST API — UploadLocation endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, upload-location]
relevance: "high"
---

# Infigo API — UploadLocation

## Summary

3 operation(s) tagged `UploadLocation` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `POST /uploadlocation` — Upload document
- `GET /uploadlocation/` — List upload locations
- `GET /uploadlocation/{id}` — Get upload location

## Endpoints

### `POST /uploadlocation`

**Upload document** — operationId `UploadLocation_UploadDocument`

Uploads a document as a MultipartFormDataStream to the specified upload location.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | The numeric (integer) id of the upload location, e.g. "5". A non-numeric value fails with 500. |

**Request body**: `object` — content types: `multipart/form-data`

| Status | Returns | Meaning |
|---|---|---|
| 200 |  | Document uploaded successfully |
| 404 | `string` | No upload location found with the provided id |
| 406 | `string` | The request is not multipart/form-data |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /uploadlocation/`

**List upload locations** — operationId `UploadLocation_ListUploadLocations`

Returns details about all upload locations.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoUploadLocation`](infigo-api-schemas.md#infigouploadlocation)[] | All upload locations |
| 404 | `string` | The upload locations could not be read |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /uploadlocation/{id}`

**Get upload location** — operationId `UploadLocation_GetUploadLocation`

Returns details about an upload location looked up by its name (not its numeric id), even though the parameter is called id.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `string` | The upload location name to look up (matched against the name, not the numeric id). |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoUploadLocation`](infigo-api-schemas.md#infigouploadlocation) | The upload location |
| 404 | `string` | Upload location by supplied name was not found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoUploadLocation`
