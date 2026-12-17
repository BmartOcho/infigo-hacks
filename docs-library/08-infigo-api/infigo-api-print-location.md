---
title: "Infigo REST API — PrintLocation endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, print-location]
relevance: "high"
---

# Infigo API — PrintLocation

## Summary

2 operation(s) tagged `PrintLocation` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /printlocation` — List print locations
- `GET /printlocation/{id}` — Get print location

## Endpoints

### `GET /printlocation`

**List print locations** — operationId `PrintLocation_ListPrintLocations`

Returns the print locations available for your account, ordered by id. Each print location includes its id, name, description and account id. The list is capped at the first 20 print locations; there is no paging to retrieve more. API authentication is required.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoPrintLocation`](infigo-api-schemas.md#infigoprintlocation)[] | Print locations (at most 20) |
| 404 | `string` | No print locations found for this account. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /printlocation/{id}`

**Get print location** — operationId `PrintLocation_GetPrintLocation`

Retrieves a specific print location by its name (not its numeric id), even though the parameter is called id. Returns the print location's id, name, description and account id.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `string` | The print location name to look up (matched against the name, not the numeric id). |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoPrintLocation`](infigo-api-schemas.md#infigoprintlocation) | Print location |
| 404 | `string` | No print location with the requested name was found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoPrintLocation`
