---
title: "Infigo REST API — AddressBook endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, address-book]
relevance: "high"
---

# Infigo API — AddressBook

## Summary

7 operation(s) tagged `AddressBook` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /addressbook` — List address books
- `POST /addressbook/assign` — Assign address book
- `POST /addressbook/delete/{id}` — Delete address book
- `GET /addressbook/getbyid/{id}` — Get address book
- `POST /addressbook/insert` — Create address book
- `GET /addressbook/paginated` — List address books (paginated)
- `POST /addressbook/update/{id}` — Update address book

## Endpoints

### `GET /addressbook`

**List address books** — operationId `AddressBook_ListAddressBooks`

This operation returns a list of all address books available within the system.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiAddressBookModel`](infigo-api-schemas.md#infigoapiaddressbookmodel)[] | Successfully retrieved address books |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /addressbook/assign`

**Assign address book** — operationId `AddressBook_AssignAddressBook`

Assign address book to a Customer, Customer role or to a Department.

**Request body**: [`InfigoAssignAddressBookModel`](infigo-api-schemas.md#infigoassignaddressbookmodel) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Address book was assigned successfully |
| 400 | `string` | Validation for provided details failed. The body is the comma-separated validation messages. |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `POST /addressbook/delete/{id}`

**Delete address book** — operationId `AddressBook_DeleteAddressBook`

Delete a existing address book with the provided identifier.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | The unique identifier of the address book to delete. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Address book was deleted successfully |
| 404 | `string` | Address book with provided identifier was not found |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `GET /addressbook/getbyid/{id}`

**Get address book** — operationId `AddressBook_GetAddressBook`

This operation retrieves detailed information about a customer based on the provided Customer identifier.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | The unique identifier of the address book to retrieve. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiAddressBookModel`](infigo-api-schemas.md#infigoapiaddressbookmodel) | Details about address book retrieved successfully |
| 404 | `string` | Address book with provided identifier was not found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /addressbook/insert`

**Create address book** — operationId `AddressBook_CreateAddressBook`

Created a new address book with provided details.

**Request body**: [`InfigoApiAddressBookModel`](infigo-api-schemas.md#infigoapiaddressbookmodel) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Address book was created successfully |
| 400 | `string` | Validation for provided details failed. The body is the comma-separated validation messages. |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `GET /addressbook/paginated`

**List address books (paginated)** — operationId `AddressBook_ListAddressBooksPaginated`

This operation returns a list of all address books paginated available within the system.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `PageIndex` | query | no | `integer` | Zero-based page index for pagination. Default is 0 (first page). |
| `PerPage` | query | no | `integer` | Number of items to return per page. Default returns all items. |
| `OrderBy` | query | no | [`InfigoOrderByFilter`](infigo-api-schemas.md#infigoorderbyfilter) | Field to order results by (e.g., Name, CreatedDate, ModifiedDate). Possible values: `0` - Id - Order by product ID `1` - Name - Order by product name |
| `SortDirection` | query | no | [`InfigoSortDirection`](infigo-api-schemas.md#infigosortdirection) | Sort direction for the results - ascending or descending. Possible values: `0` - Asc - Sort in ascending order (A to Z, 0 to 9) `1` - Desc - Sort in descending order (Z to A, 9 to 0) |
| `Search` | query | no | `string` | Search term to filter address books by name or description. Performs a case-insensitive partial match. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiAddressBookModel`](infigo-api-schemas.md#infigoapiaddressbookmodel)[] | Successfully retrieved address books |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /addressbook/update/{id}`

**Update address book** — operationId `AddressBook_UpdateAddressBook`

Update a existing address book with the provided identifier.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | The unique identifier of the address book to update. |

**Request body**: [`InfigoApiAddressBookModel`](infigo-api-schemas.md#infigoapiaddressbookmodel) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Address book was updated successfully |
| 400 | `string` | Validation for provided details failed. The body is the comma-separated validation messages. |
| 404 | `string` | Address book with provided identifier was not found |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiAddressBookModel`, `InfigoApiResponseObject`, `InfigoAssignAddressBookModel`, `InfigoOrderByFilter`, `InfigoSortDirection`
