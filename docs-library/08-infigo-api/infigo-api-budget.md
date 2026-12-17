---
title: "Infigo REST API — Budget endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, budget]
relevance: "high"
---

# Infigo API — Budget

## Summary

2 operation(s) tagged `Budget` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `POST /budget/adjust` — Adjust customer budget
- `GET /budget/getbudgets` — List customer budgets

## Endpoints

### `POST /budget/adjust`

**Adjust customer budget** — operationId `Budget_AdjustCustomerBudget`

Adjusts one or more customers' budgets. Accepts a single object or an array. All entries are validated up front: an invalid entry, an unknown customer, or a batch over the MaxBudgetAdjustmentsPerRequest limitation setting rejects the whole request with 400 and changes nothing. Otherwise each entry is applied and returns its own success/failure result.

**Request body**: [`InfigoBudgetAdjustmentRequest`](infigo-api-schemas.md#infigobudgetadjustmentrequest)[] — content types: `application/json`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoBudgetAdjustmentResponse`](infigo-api-schemas.md#infigobudgetadjustmentresponse) | Per-item adjustment results. |
| 400 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | Invalid input |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /budget/getbudgets`

**List customer budgets** — operationId `Budget_ListCustomerBudgets`

Returns a paginated list of the budgets currently applicable to a customer (Amount, Used, Updated, Created per entry) and the available budget total across all valid budgets. Customer is resolved by Id, Guid, Username, or Email. Paging: PageIndex is 0-based (default 0); PerPage 0 or omitted uses the maximum API page size (ApiMaxPageSize limitation setting); a larger PerPage is rejected with 400.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `PageIndex` | query | no | `integer` |  |
| `PerPage` | query | no | `integer` |  |
| `CustomerId` | query | no | `string` | Customer identifier. Resolved by Id, Guid, Username, or Email. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoCustomerBudgetsResponse`](infigo-api-schemas.md#infigocustomerbudgetsresponse) | The customer's applicable budgets. |
| 400 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | Invalid input |
| 404 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | Customer not found |
| 500 | [`InfigoProblemDetailsV2`](infigo-api-schemas.md#infigoproblemdetailsv2) | An unexpected error occurred while retrieving the budgets. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoBudgetAdjustmentRequest`, `InfigoBudgetAdjustmentResponse`, `InfigoCustomerBudgetsResponse`, `InfigoProblemDetailsV2`
