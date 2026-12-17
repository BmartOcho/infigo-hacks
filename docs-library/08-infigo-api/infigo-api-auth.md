---
title: "Infigo REST API — Auth endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, auth]
relevance: "high"
---

# Infigo API — Auth

## Summary

1 operation(s) tagged `Auth` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /auth` — Get authentication record

## Endpoints

### `GET /auth`

**Get authentication record** — operationId `Auth_GetAuthenticationRecord`

This operation retrieves the authentication record associated with a specific API Key

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | The API Key of the record. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoAuthentication`](infigo-api-schemas.md#infigoauthentication) | Authentication record |
| 404 | `string` | No Authentication Record found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoAuthentication`
