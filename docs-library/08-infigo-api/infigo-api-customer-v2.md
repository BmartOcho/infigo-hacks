---
title: "Infigo REST API — CustomerV2 endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, customer-v2]
relevance: "high"
---

# Infigo API — CustomerV2

## Summary

1 operation(s) tagged `CustomerV2` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /customer/v2` — List customers

## Endpoints

### `GET /customer/v2`

**List customers** — operationId `CustomerV2_ListCustomers`

Returns a paginated list of customer details with optional filtering by roles, status, activity dates, and creation dates.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `PageIndex` | query | no | `integer` |  |
| `PerPage` | query | no | `integer` |  |
| `Role` | query | no | `string`[] | Filter by customer roles (system names). Defaults to 'Registered' if not specified. Multiple roles can be specified. |
| `Status` | query | no | [`InfigoApiCustomerStatus`](infigo-api-schemas.md#infigoapicustomerstatus)[] | Filter by customer status. Multiple statuses can be specified. Possible values: `0` - NotActive - Account is deactivated; customer cannot log in or access the storefront. `1` - Active - Account is active; customer can log in and place orders normally. `2` - Invited - Customer has been invited but has not yet completed account activation. |
| `LastActivityFrom` | query | no | `string(date-time)` | Filter customers with last activity date on or after this date. |
| `LastActivityTo` | query | no | `string(date-time)` | Filter customers with last activity date on or before this date. |
| `CreatedFrom` | query | no | `string(date-time)` | Filter customers created on or after this date. |
| `CreatedTo` | query | no | `string(date-time)` | Filter customers created on or before this date. |
| `OrderDirection` | query | no | [`InfigoApiOrderDirection`](infigo-api-schemas.md#infigoapiorderdirection) | Customers sorting direction. Defaults to 'Asc'. Possible values: `0` - Asc - Sort results in ascending order. `1` - Desc - Sort results in descending order. |
| `OrderBy` | query | no | [`InfigoApiCustomerOrderBy`](infigo-api-schemas.md#infigoapicustomerorderby) | Customers sorting by column. Defaults to 'Id'. Possible values: `0` - Id - Sort by customer identifier. `1` - FirstName - Sort by customer first name. `2` - LastName - Sort by customer last name. `3` - Email - Sort by customer email address. |
| `IncludeBudgetData` | query | no | `boolean` | When true, each returned customer includes their available budget total; when omitted or false the field is null and the per-customer budget calculation is skipped. Defaults to false. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiPagedResult_1_ApiCustomer`](infigo-api-schemas.md#infigoapipagedresult_1_apicustomer) | Successfully retrieved customers |
| 400 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | Invalid input |
| 500 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | The customers could not be retrieved due to a server error. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiCustomerOrderBy`, `InfigoApiCustomerStatus`, `InfigoApiOrderDirection`, `InfigoApiPagedResult_1_ApiCustomer`, `InfigoProblemDetailsV2`
