---
title: "Infigo REST API — Department endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, department]
relevance: "high"
---

# Infigo API — Department

## Summary

2 operation(s) tagged `Department` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /department` — List departments
- `GET /department/{id}` — Get department

## Endpoints

### `GET /department`

**List departments** — operationId `Department_ListDepartments`

Returns a paginated list of departments, each with every field as stored, whatever the admin settings say: codes, tax exempt, VAT number and status, custom fields, senders, approver, MIS configurations, extra data, payment methods, shipping methods, addresses and address books.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `PageIndex` | query | no | `integer` | Zero-based page index for pagination. Default is 0 (first page). |
| `PerPage` | query | no | `integer` | Number of departments to return per page. Absent, 0 or less = the platform's maximum API page size, which is also the upper limit. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiPagedResult_1_ApiDepartment`](infigo-api-schemas.md#infigoapipagedresult_1_apidepartment) | Successfully retrieved departments |
| 400 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | Invalid input |
| 500 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | The departments could not be retrieved due to a server error. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `GET /department/{id}`

**Get department** — operationId `Department_GetDepartment`

Returns a department with every field as stored, whatever the admin settings say: codes, tax exempt, VAT number and status, custom fields, senders, approver, MIS configurations, extra data, payment methods, shipping methods, addresses, address books and a page of its customer identifiers.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | The unique identifier of the department to retrieve. |
| `CustomerPageIndex` | query | no | `integer` | Zero-based index of the customer identifiers page to return. Defaults to 0. |
| `CustomerPerPage` | query | no | `integer` | Number of customer identifiers to return per page. Absent, 0 or less = the platform's maximum API page size, which is also the upper limit. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiDepartmentDetailed`](infigo-api-schemas.md#infigoapidepartmentdetailed) | Successfully retrieved the department |
| 400 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | Invalid input |
| 404 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | No department found with the provided identifier |
| 500 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | The department could not be retrieved due to a server error. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiDepartmentDetailed`, `InfigoApiPagedResult_1_ApiDepartment`, `InfigoProblemDetailsV2`
