---
title: "Infigo REST API — SSOUrl endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, ssourl]
relevance: "high"
---

# Infigo API — SSOUrl

## Summary

1 operation(s) tagged `SSOUrl` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /ssourl` — Generate SSO URL

## Endpoints

### `GET /ssourl`

**Generate SSO URL** — operationId `SSOUrl_GenerateSsoUrl`

Returns an individual URL to login a user. It will create the user if required and returns the login URL which will automatically login the user into Infigo. Additionally, it will return the cookie ticket and a creation flag.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | The customer's email address or GUID. A numeric customer Id or a username is not accepted. |
| `returnUrl` | query | no | `string` | The URL the user should be redirected to after successful authorization. Can be null to return to the home page |
| `errorUrl` | query | no | `string` | The URL the user should be redirected to after a failed authorization. Can be null to return to the home page |
| `logoutUrl` | query | no | `string` | The URL the user should be redirected to after logout. Requires 'LogoutUrl' customer additional attribute. If null, the user will only be logged out from Infigo without redirection. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiCustomerSsoResult`](infigo-api-schemas.md#infigoapicustomerssoresult) | Successfully retrieved customer SSO |
| 400 | `string` | A logoutUrl was supplied but the 'LogoutUrl' customer additional attribute is not configured. |
| 500 | `string` | The login information could not be created, e.g. the customer could not be found or created from the identifier, or the customer is a system administrator or system account. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiCustomerSsoResult`
