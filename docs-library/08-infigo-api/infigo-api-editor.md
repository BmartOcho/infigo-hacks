---
title: "Infigo REST API — Editor endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, editor]
relevance: "high"
---

# Infigo API — Editor

## Summary

4 operation(s) tagged `Editor` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `POST /editor/createjob` — Create job
- `GET /editor/duplicatejob` — Duplicate job
- `GET /editor/linkfor` — Get editor link
- `POST /editor/touchjob` — Touch job

## Endpoints

### `POST /editor/createjob`

**Create job** — operationId `Editor_CreateJob`

Creates a new job for a product using variable data from an existing MegaEdit job. The returned editor link is for the specific job created.

**Request body**: [`InfigoApiEditorLinkToRequest`](infigo-api-schemas.md#infigoapieditorlinktorequest) — content types: `application/json`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiEditorResult`](infigo-api-schemas.md#infigoapieditorresult) | Job created successfully. |
| 400 | [`InfigoProblemDetails`](infigo-api-schemas.md#infigoproblemdetails) | Validation failed (e.g. unknown customer, product or base job). Errors lists the failing fields. |
| 500 | [`InfigoProblemDetails`](infigo-api-schemas.md#infigoproblemdetails) | The job could not be created due to a server error. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `GET /editor/duplicatejob`

**Duplicate job** — operationId `Editor_DuplicateJob`

Using this operation, you can create a one-to-one clone of an existing job, and a new job ID will be provided as a result.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `jobId` | query | yes | `string` | The Job ID with Prefix is used to identify supported Dynamic and Infigo Products. For example, you may use the prefix **d50** to specify a Job ID. |
| `addInBasketStatus` | query | no | `boolean` | This flag controls whether the in-basket status should be added to the duplicated job. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string` | After the operation, a new Job ID will be provided as the result. |
| 400 | `string` | Validation failed, response will include a list of errors. |
| 404 | `string` | This indicates that the supplied job ID could not be located within the Infigo system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /editor/linkfor`

**Get editor link** — operationId `Editor_GetEditorLink`

This function generates a link for embedding the editor into an iFrame. The generated link authenticates the user and has a short-lived validity period. You must specify the product ID, and optionally, the orderline item ID if you intend to edit an existing product (such as a basket item or saved project). Please check the Infigo Iframe integration (https://wiki-iframe.private.infigosoftware.rocks/) for more information

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | yes | `string(uuid)` | The customer identifier is a required parameter for this API, and it can be one of the following values: - `Id`: Use the customer's unique numeric identifier by including it in the **path**. - `Guid`: Use the customer's unique globally-unique identifier (GUID). Include it in the **query string**. - `Username`: Use the customer's username. Include it in the **query string**. - `Email`: Use the customer's email address. Include it in the **query string**. |
| `orderlineItemId` | query | no | `string` | When you intend to edit an existing item, such as a basket or a saved project, you must specify the item's identifier here. |
| `quantity` | query | no | `integer` | This field represents the quantity of the item. If no value is provided, the default quantity is set to 1. |
| `errorUrl` | query | no | `string` | Specify the URL for the iFrame to display in case of an authentication error. |
| `embeddedMode` | query | no | `boolean` | Use this flag to determine whether the editor should operate in embedded mode. The specific mode depends on the editor being used. If uncertain, leave unset to use the most suitable default mode. |
| `embeddedOperationMode` | query | no | `boolean` | Use this flag to determine whether the editor should run in embedded operation mode. The specific operation mode varies depending on the editor in use. If you're unsure, it's advisable to leave this flag unset to utilize the most suitable default mode. Note that setting `embbedOperationMode` to true is necessary for the editor ('ME') to display a save button. |
| `productSku` | query | no | `string` | Use the Product SKU when you need to target a product based on its SKU rather than its Product ID. |
| `productId` | query | no | `integer` | The Product ID is used when no SKU is provided. It is required when neither an SKU nor an orderlineitemId is provided. |
| `mode` | query | no | [`InfigoMultipartEditorMode`](infigo-api-schemas.md#infigomultiparteditormode) | The editor mode for multipart products. Options: Normal, Iframe, EmbeddedIframe. Possible values: `0` - Normal `1` - Iframe `2` - EmbeddedIframe |
| `enableEditOptions` | query | no | `boolean` | When enabled in iframe mode, shows an 'Edit Options' button allowing users to return to the product page to modify attribute selections while preserving the job. |
| `hideElements` | query | no | `string`[] | Array of UI element names to hide in the editor. Valid values: 'addToBasket'. This allows external systems to customize the editor UI based on their integration needs. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string` | This link is used to embed the editor within an iFrame |
| 400 | `string` | Validation failed, response will include a list of errors. |
| 404 | `string` | This indicates that the product with the supplied ID or SKU or customer with the supplied ID could not be located in the system. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /editor/touchjob`

**Touch job** — operationId `Editor_TouchJob`

This endpoint is designed to mark a job as used or touched, adding the current timestamp. This action prevents the job from being cleaned up or removed immediately. It can be useful when you want to retain a job for an indefinite period.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | no | `string` | The orderline item identifier can take one of two values: - `Shopping Cart ID`: This represents the identifier associated with a shopping cart item. - `Job ID`: This represents the identifier associated with a job. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoTouchJobResponseModel`](infigo-api-schemas.md#infigotouchjobresponsemodel) |  |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiEditorLinkToRequest`, `InfigoApiEditorResult`, `InfigoMultipartEditorMode`, `InfigoProblemDetails`, `InfigoTouchJobResponseModel`
