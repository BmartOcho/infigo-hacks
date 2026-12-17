---
title: "Infigo REST API — Customer endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, customer]
relevance: "high"
---

# Infigo API — Customer

## Summary

6 operation(s) tagged `Customer` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /customer` — Get customer
- `GET /customer/` — List customers
- `POST /customer/` — Create or update customer
- `POST /customer/delete/{customerId}` — Delete customer
- `POST /customer/migrate` — Migrate customer data
- `POST /customer/updaterewardpoints/{customerId}` — Update reward points

## Endpoints

### `GET /customer`

**Get customer** — operationId `Customer_GetCustomer`

This operation retrieves detailed information about a customer based on the provided Customer identifier.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string` | The customer identifier is a required parameter for this API, and it can be one of the following values: - `Id`: Use the customer's unique numeric identifier by including it in the **path**. - `Guid`: Use the customer's unique globally-unique identifier (GUID). Include it in the **query string**. - `Username`: Use the customer's username. Include it in the **query string**. - `Email`: Use the customer's email address. Include it in the **query string**. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiCustomer`](infigo-api-schemas.md#infigoapicustomer) |  |
| 404 | `string` | Indicates that the requested customer could not be found in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /customer/`

**List customers** — operationId `Customer_ListCustomers`

Returns a list of all customer IDs in the system. Use this endpoint to enumerate customers for batch operations, reporting, or synchronization with external systems. Each ID can be used with the Get endpoint to retrieve full customer details. Related endpoints: Get, Post, Delete.

| Status | Returns | Meaning |
|---|---|---|
| 200 | `integer`[] | Array of all customer IDs in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /customer/`

**Create or update customer** — operationId `Customer_CreateOrUpdateCustomer`

Creates a new customer or updates an existing customer record. The operation is idempotent - if a customer with the provided email or username exists, their record is updated; otherwise, a new customer is created. Supports setting all customer properties including profile information, addresses, and custom attributes. Related endpoints: Get, Delete, CustomerList.

**Request body**: [`InfigoApiCustomer`](infigo-api-schemas.md#infigoapicustomer) — content types: `application/json`, `application/xml`

Customer details for creation or update. Email or Username is used to identify existing customers.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoCreateOrUpdateCustomerApiResponse`](infigo-api-schemas.md#infigocreateorupdatecustomerapiresponse) | Customer created or updated successfully. Response includes CustomerId. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /customer/delete/{customerId}`

**Delete customer** — operationId `Customer_DeleteCustomer`

Delete an existing Customer record

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `customerId` | path | yes | `string` | The customer identifier, passed in the query string. It can be the customer's numeric `Id`, `Guid`, `Username` or `Email`. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Indicates that the customer record has been successfully deleted. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 404 | `string` | Indicates that the requested customer could not be found in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /customer/migrate`

**Migrate customer data** — operationId `Customer_MigrateCustomerData`

Migrates all data (basket, saved projects, images) for a specific user A (usually a guest) to another existing user B.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `fromCustomer` | query | yes | `string(uuid)` | The user identifier (Guid) of the source user |
| `toCustomer` | query | yes | `string(uuid)` | The user identifier (Guid) of the target user |

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Indicates the successful migration of customer data. |
| 404 | `string` | If the reference provided in the request is not found, the response should contain a detailed error message. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /customer/updaterewardpoints/{customerId}`

**Update reward points** — operationId `Customer_UpdateRewardPoints`

Adjusts the reward points balance for a customer. Supports both relative adjustments (add/subtract points) and absolute adjustments (set to specific value). Useful for loyalty program integrations, manual corrections, or promotional point awards. Requires the Reward Points feature to be enabled in system settings. Related endpoints: Get.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `customerId` | path | yes | `string` | The customer identifier, passed in the query string. It can be the customer's numeric `Id`, `Guid`, `Username` or `Email`. |

**Request body**: [`InfigoUpdateRewardPoints`](infigo-api-schemas.md#infigoupdaterewardpoints) — content types: `application/json`, `application/xml`

Reward points adjustment details including point value, adjustment type (absolute/relative), and optional message.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Reward points successfully updated. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 404 | `string` | Customer not found or Reward Points feature is disabled. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiCustomer`, `InfigoApiResponseObject`, `InfigoCreateOrUpdateCustomerApiResponse`, `InfigoUpdateRewardPoints`
