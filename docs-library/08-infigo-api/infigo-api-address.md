---
title: "Infigo REST API — Address endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, address]
relevance: "high"
---

# Infigo API — Address

## Summary

5 operation(s) tagged `Address` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `POST /address/assign` — Assign address
- `POST /address/delete` — Delete address
- `GET /address/getallbycustomerid` — List customer addresses
- `GET /address/getbyid/{id}` — Get address
- `POST /address/update/{id}` — Update address

## Endpoints

### `POST /address/assign`

**Assign address** — operationId `Address_AssignAddress`

Assign address to a Customer, Department or to an Address Book.

**Request body**: [`InfigoAssignApiAddressModel`](infigo-api-schemas.md#infigoassignapiaddressmodel) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Address was assigned successfully |
| 400 | `string` | Validation for provided details failed. The body is the comma-separated validation messages. |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `POST /address/delete`

**Delete address** — operationId `Address_DeleteAddress`

Delete a existing address with the provided identifier.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `integer` | The unique identifier of the address to delete. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Address was deleted successfully |
| 404 | `string` | Address with provided identifier was not found |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `GET /address/getallbycustomerid`

**List customer addresses** — operationId `Address_ListCustomerAddresses`

Retrieves all addresses associated with a specific customer. Includes billing, shipping, and any custom addresses. Use this to populate address selection dropdowns or sync customer addresses with external systems. Related endpoints: GetById, Assign.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `customerId` | query | no | `integer` | Customer ID to retrieve addresses for. |
| `id` | query | no | `integer` | Customer identifier. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress)[] | Array of customer addresses with full details. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /address/getbyid/{id}`

**Get address** — operationId `Address_GetAddress`

This operation retrieves detailed information about an address with the provided address identifier.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | The unique identifier of the address to retrieve. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) | Details about address retrieved successfully |
| 404 | `string` | Address with provided identifier was not found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /address/update/{id}`

**Update address** — operationId `Address_UpdateAddress`

Update a existing address with the provided identifier.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | The unique identifier of the address to update. |

**Request body**: [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Address was updated successfully |
| 400 | `string` | Validation for provided details failed. The body is the comma-separated validation messages. |
| 404 | `string` | Address with provided identifier was not found |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiAddress`, `InfigoApiResponseObject`, `InfigoAssignApiAddressModel`
