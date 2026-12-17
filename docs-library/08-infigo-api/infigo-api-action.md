---
title: "Infigo REST API — Action endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, action]
relevance: "high"
---

# Infigo API — Action

## Summary

1 operation(s) tagged `Action` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /v2/action/getstatus/{actionId}` — Get action status

## Endpoints

### `GET /v2/action/getstatus/{actionId}`

**Get action status** — operationId `Action_GetThumbnailStatus`

Gets the status of a thumbnail generation or ValidateAndCreate record order action. An ended action is removed when its status is first read, and a server restart removes an unfinished one. A ValidateAndCreate order is still processed after a restart, so its CallbackUrl is the reliable way to receive the outcome.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `actionId` | path | yes | `string(uuid)` | The unique identifier (GUID) of the action to retrieve status for. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoImmediateActionRecordDisplayModel`](infigo-api-schemas.md#infigoimmediateactionrecorddisplaymodel) | Record found successfully and details about it |
| 400 | [`InfigoProblemDetails`](infigo-api-schemas.md#infigoproblemdetails) | The action id is not a GUID. |
| 404 | [`InfigoProblemDetails`](infigo-api-schemas.md#infigoproblemdetails) | No action with the provided id was found, or it has been removed. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoImmediateActionRecordDisplayModel`, `InfigoProblemDetails`
