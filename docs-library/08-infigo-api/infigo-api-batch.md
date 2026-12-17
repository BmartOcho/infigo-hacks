---
title: "Infigo REST API — Batch endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, batch]
relevance: "high"
---

# Infigo API — Batch

## Summary

2 operation(s) tagged `Batch` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `POST /batch/enqueue` — Enqueue batch
- `GET /batch/get` — Get batch job

## Endpoints

### `POST /batch/enqueue`

**Enqueue batch** — operationId `Batch_EnqueueBatch`

Adds batch job items to the processing queue. Supports various job types including stock updates, product imports, and more. Jobs are processed asynchronously and results are sent to the specified callback URL. Maximum 500 jobs per request. Use the Get endpoint with the returned job GUID to monitor progress. Related endpoints: Get.

**Request body**: [`InfigoApiBatchJobsModel`](infigo-api-schemas.md#infigoapibatchjobsmodel) — content types: `application/json`, `application/xml`

Batch job configuration including callback URL and list of job items to process.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoBatchJobCallbackModel`](infigo-api-schemas.md#infigobatchjobcallbackmodel) | Batch job created successfully. Response includes job GUID for tracking. |
| 400 | `string` | Invalid request - callback URL invalid, too many jobs, or validation error. |
| 404 | `string` | Job type not found or API authentication invalid. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /batch/get`

**Get batch job** — operationId `Batch_GetBatchJob`

Get job details with pagination and filtering. Use 'status' to filter items by status. Use 'pageIndex' (0-based, default 0) and 'perPage' to paginate; 'perPage' 0 or omitted uses the maximum API page size (ApiMaxPageSize limitation setting). Use 'includePayload' to include item payloads.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `Id` | query | yes | `string` | Should be in GUID format |
| `IncludePayload` | query | no | `boolean` | Include item payloads in response |
| `PageIndex` | query | no | `integer` |  |
| `PerPage` | query | no | `integer` |  |
| `Status` | query | no | [`InfigoBatchJobItemStatusEnum`](infigo-api-schemas.md#infigobatchjobitemstatusenum) | Filter by item status (Pending, Failed, Finished). Omit for all items. Possible values: `5` - Pending - Item is waiting to be processed `10` - Failed - Item processing failed with an error `15` - Finished - Item has been successfully processed |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoBatchJobItemsInfoModel`](infigo-api-schemas.md#infigobatchjobitemsinfomodel) | Batch job details including the requested page of job items and their statuses. |
| 400 | `string` | The filter is invalid (Id missing or not a GUID, negative pageIndex, or perPage above ApiMaxPageSize); the plain-text body lists the validation errors. |
| 404 | `string` | Batch job with the specified GUID not found. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiBatchJobsModel`, `InfigoBatchJobCallbackModel`, `InfigoBatchJobItemStatusEnum`, `InfigoBatchJobItemsInfoModel`
