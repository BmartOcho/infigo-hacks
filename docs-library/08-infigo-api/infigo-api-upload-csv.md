---
title: "Infigo REST API — UploadCSV endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, upload-csv]
relevance: "high"
---

# Infigo API — UploadCSV

## Summary

1 operation(s) tagged `UploadCSV` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `POST /uploadcsv` — Upload CSV file

## Endpoints

### `POST /uploadcsv`

**Upload CSV file** — operationId `UploadCSV_UploadCsvFile`

Uploads a CSV file as a MultipartFormDataStream for the specified user.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | The customer identifier is a required parameter for this API, and it can be one of the following values: - `Id`: Use the customer's unique numeric identifier by including it in the **path**. - `Guid`: Use the customer's unique globally-unique identifier (GUID). Include it in the **query string**. - `Username`: Use the customer's username. Include it in the **query string**. - `Email`: Use the customer's email address. Include it in the **query string**. |
| `type` | query | no | [`InfigoCSVUploadType`](infigo-api-schemas.md#infigocsvuploadtype) | How the CSV file is used. Defaults to UsedInEditor. Possible values: `0` - UsedInEditor - The CSV is stored as the customer's data source for the editor. `1` - BatchUpload - The CSV is processed as a batch upload for the customer. |

**Request body**: `object` — content types: `multipart/form-data`

| Status | Returns | Meaning |
|---|---|---|
| 200 |  | The CSV file was uploaded. The body is empty. |
| 400 | `string` | The uploaded file could not be stored. The body is empty. |
| 404 | `string` | No customer was found for the supplied identifier, or the batch CSV could not be processed. |
| 406 | `string` | The request body is not multipart/form-data. The body is a JSON string message. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoCSVUploadType`
