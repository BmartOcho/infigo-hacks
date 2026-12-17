---
title: "Infigo REST API — Account endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, account]
relevance: "high"
---

# Infigo API — Account

## Summary

1 operation(s) tagged `Account` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /account` — Get authentication cookie — **deprecated**
- 1 of 1 operations are marked deprecated; prefer the non-deprecated / V2 alternative.

## Endpoints

### `GET /account` *(deprecated)*

**Get authentication cookie** — operationId `Account_GetAuthenticationCookie`

Returns cookie ticket based on Email address passed in. It will also create a new user in the system if it doesnt exist. The cookie name is also passed along. If the cookie name is not passed, the AppHarbor security plug-in is used. **use SSOCookie endpoint instead**

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | The customer's email address or GUID. A numeric customer Id or a username is not accepted. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiCustomerToken`](infigo-api-schemas.md#infigoapicustomertoken) | The system has successfully generated a token based on the provided information. |
| 404 | `string` | The token could not be created: the customer could not be found or created (e.g. registration is prohibited or the identifier is not an email/GUID), or the customer is a system administrator or system account. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiCustomerToken`
