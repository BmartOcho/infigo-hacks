---
title: "Infigo REST API — Storefront endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, storefront]
relevance: "high"
---

# Infigo API — Storefront

## Summary

10 operation(s) tagged `Storefront` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /storefront` — List storefronts
- `POST /storefront` — Create storefront
- `GET /storefront/current` — Get current storefront
- `GET /storefront/current/scss` — Get editor SCSS template
- `POST /storefront/current/scss` — Upload editor CSS
- `GET /storefront/current/setup` — Get storefront setup
- `GET /storefront/{identifier}` — Get storefront
- `PUT /storefront/{identifier}` — Update storefront
- `DELETE /storefront/{identifier}` — Delete storefront
- `POST /storefront/{identifier}/token` — Create API token

## Endpoints

### `GET /storefront`

**List storefronts** — operationId `Storefront_ListStorefronts`

Retrieves a list of all storefronts in the platform. Returns configuration details, status, and settings for each storefront. Requires platform-level authorization.**Available only for platform API Tokens**

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoGetStorefrontAdminModel`](infigo-api-schemas.md#infigogetstorefrontadminmodel)[] | List of all storefronts |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /storefront`

**Create storefront** — operationId `Storefront_CreateStorefront`

Creates a new storefront with the specified configuration. Includes bundle setup, domain aliases, and initial settings. Requires platform-level authorization.**Available only for platform API Tokens**

**Request body**: [`InfigoCreateStorefrontModel`](infigo-api-schemas.md#infigocreatestorefrontmodel) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoCreateStorefrontModelResult`](infigo-api-schemas.md#infigocreatestorefrontmodelresult) |  |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /storefront/current`

**Get current storefront** — operationId `Storefront_GetCurrentStorefront`

Retrieves information about the storefront associated with the current API token. Returns the storefront's basic configuration and status.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoGetStorefrontModel`](infigo-api-schemas.md#infigogetstorefrontmodel) |  |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /storefront/current/scss`

**Get editor SCSS template** — operationId `Storefront_GetEditorScssTemplate`

Retrieves the SCSS template file used for customizing the editor appearance. This template can be modified and uploaded via UploadCss to change editor styles.

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string` | Scss, or null when no SCSS template is available. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /storefront/current/scss`

**Upload editor CSS** — operationId `Storefront_UploadEditorCss`

Uploads a custom CSS file to override the default editor styles for the storefront. The file is saved in both original and override locations.

**Request body**: `object` — content types: `multipart/form-data`

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | CSS uploaded with success |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /storefront/current/setup`

**Get storefront setup** — operationId `Storefront_GetStorefrontSetup`

Get the basic setup of the storefront

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoStorefrontSetupModel`](infigo-api-schemas.md#infigostorefrontsetupmodel) |  |
| 500 | `string` | Internal server error |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `GET /storefront/{identifier}`

**Get storefront** — operationId `Storefront_GetStorefront`

Retrieves detailed information about a specific storefront by its ID or name. Returns configuration, bundles, aliases, and status information.**Available only for platform API Tokens**

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `identifier` | path | yes | `string` | Storefront Id or Name |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoGetStorefrontAdminModel`](infigo-api-schemas.md#infigogetstorefrontadminmodel) | Storefront details |
| 404 | `string` | Storefront not found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `PUT /storefront/{identifier}`

**Update storefront** — operationId `Storefront_UpdateStorefront`

Updates an existing storefront's configuration. Can modify name, status, bundles, and domain aliases. The storefront must be in active status to be updated.**Available only for platform API Tokens**

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `identifier` | path | yes | `string` | Storefront Id or Name |

**Request body**: [`InfigoUpdateStorefrontModel`](infigo-api-schemas.md#infigoupdatestorefrontmodel) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 |  | The storefront was updated. The body is empty. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 404 | `string` | Storefront by supplied identifier was not found. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `DELETE /storefront/{identifier}`

**Delete storefront** — operationId `Storefront_DeleteStorefront`

Disables and marks a storefront as deleted. The storefront will no longer be accessible but data is retained. Cannot delete an already deleted storefront.**Available only for platform API Tokens**

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `identifier` | path | yes | `string` | Storefront Id or Name |

| Status | Returns | Meaning |
|---|---|---|
| 200 |  | The storefront was deleted. The body is empty. |
| 400 | `string` | The storefront is already deleted. |
| 404 | `string` | Storefront by supplied identifier was not found. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /storefront/{identifier}/token`

**Create API token** — operationId `Storefront_CreateApiToken`

Generates a new API authentication token for the specified storefront. The token can be used for API access to that storefront's resources.**Available only for platform API Tokens**

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `identifier` | path | yes | `string` | Storefront Id or Name |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiAuthenticationTokenModelResult`](infigo-api-schemas.md#infigoapiauthenticationtokenmodelresult) |  |
| 404 | `string` | Storefront by supplied identifier was not found. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiAuthenticationTokenModelResult`, `InfigoApiResponseObject`, `InfigoCreateStorefrontModel`, `InfigoCreateStorefrontModelResult`, `InfigoGetStorefrontAdminModel`, `InfigoGetStorefrontModel`, `InfigoStorefrontSetupModel`, `InfigoUpdateStorefrontModel`
