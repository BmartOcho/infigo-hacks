---
title: "Infigo REST API — Job endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, job]
relevance: "high"
---

# Infigo API — Job

## Summary

2 operation(s) tagged `Job` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /job` — Get next job
- `POST /job/` — Update job

## Endpoints

### `GET /job`

**Get next job** — operationId `Job_GetNextJob`

This will bring the next available item to the the download queue, the return will have a unique download Id.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | The numeric (integer) id of the hot folder whose queue to read, e.g. "12". Use List hot folders to find hot folder ids. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoJob`](infigo-api-schemas.md#infigojob) | The next job awaiting processing in the queue, or null when no job is queued for the hot folder. |
| 404 | `string` | The job queue could not be read for the given hot folder (e.g. the id is not a numeric hot folder id or no such hot folder exists). |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /job/`

**Update job** — operationId `Job_UpdateJobStatus`

Updates the status of an existing job in the download queue. Use this to mark jobs as completed, failed, or in progress. Job status updates are used to track processing progress and trigger cleanup of completed downloads. Related endpoints: Get.

**Request body**: [`InfigoSetJobModel`](infigo-api-schemas.md#infigosetjobmodel) — content types: `application/json`, `application/xml`

Job status update containing the download ID and new status value.

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Job status updated successfully. |
| 404 | `string` | Job with the specified download ID not found. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoJob`, `InfigoSetJobModel`
