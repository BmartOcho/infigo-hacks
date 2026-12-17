---
title: "Infigo REST API — Thumbnail endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, thumbnail]
relevance: "high"
---

# Infigo API — Thumbnail

## Summary

2 operation(s) tagged `Thumbnail` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `POST /thumbnail/generate` — Generate thumbnail
- `GET /thumbnail/getstatus/{actionId}` — Get thumbnail status (deprecated) — **deprecated**
- 1 of 2 operations are marked deprecated; prefer the non-deprecated / V2 alternative.

## Endpoints

### `POST /thumbnail/generate`

**Generate thumbnail** — operationId `Thumbnail_GenerateThumbnail`

### POST /Thumbnail/Generate

#### Summary

- **Operation**: Generate a Thumbnail
- **HTTP Method**: POST
- **Tags**: Thumbnail Generation

#### Request Body

- **Format**: application/json
- **Content**:
  - `Customer`: Optional customer identifier. Either customer ID, GUID, or email/username. A new guest user will be created if nothing provided.
  - `Product`: Product Identifier (SKU or Infigo Product ID).
  - `ProductAttributes`: A list of name/value pairs for product attributes. The attributes must be attached to the product. For attributes with preselected value, if nothing is provided to the API, the default value will be selected.
    - `Key`: The attribute name.
    - `Value`: The attribute value.
  - `VariableItems`: A list of variable set name/variable item name/value pairs.
    - `VariableSetName`: The name of the variable set.
    - `VariableItemName`: The name of the variable item.
    - `Value`: The value of the variable item.
  - `NotificationUrl`: Optional postback URL when the operation is complete. Either 200 or 403 in case something went wrong in the process of creating the thumbnail. An error message will come along with the request.

#### Example Request

```json
{
  "Customer": "customer123",
  "Product": "SKU12345",
  "ProductAttributes": [
    {
      "Key": "Color",
      "Value": "Red"
    }
  ],
  "VariableItems": [
    {
      "VariableSetName": "Variable set name here",
      "VariableItemName": "Text",
      "Value": "Sample text"
    },
    {
      "VariableSetName": "Variable set name here",
      "VariableItemName": "RichText",
      "Value": "Sample rich text"
    },
    {
      "VariableSetName": "Variable set name here",
      "VariableItemName": "Boolean",
      "Value": "true"
    },
    {
      "VariableSetName": "Variable set name here",
      "VariableItemName": "Number",
      "Value": "123"
    },
    {
      "VariableSetName": "Variable set name here",
      "VariableItemName": "Date",
      "Value": "2024-05-20"
    },
    {
      "VariableSetName": "Variable set name here",
      "VariableItemName": "Time",
      "Value": "12:34:56"
    },
    {
      "VariableSetName": "Variable set name here",
      "VariableItemName": "List",
      "Value": "["item1", "item2"]"
    },
    {
      "VariableSetName": "Variable set name here",
      "VariableItemName": "Color",
      "Value": "#FFFFFF"
    },
    {
      "VariableSetName": "Variable set name here",
      "VariableItemName": "Image as URL",
      "Value": "https://example.com/image.jpg"
    },
    {
      "VariableSetName": "Variable set name here",
      "VariableItemName": "Image from an existing album. In case of multiple albums or media with the same name, the first will always be picked.}",
      "Value": "{ \"AlbumName\": \"Default\", \"AlbumMedia\": \"mediaName.jpg\}"
    },
    {
      "VariableSetName": "Variable set name here",
      "VariableItemName": "Image as base64. Convert images to base64 and set it as value.}",
      "Value": "data:image/png;base64,HereIsTheDataString"
    }
  ],
  "NotificationUrl": "https://example.com/notify"
}

**Request body**: [`InfigoApiThumbnailRequest`](infigo-api-schemas.md#infigoapithumbnailrequest) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoApiThumbnailResponse`](infigo-api-schemas.md#infigoapithumbnailresponse) | #### Successful Response (200) - **Description**: A response that includes the thumbnail URL that will be available after the thumbnail is generated. ApiResult will include the request details. In case a new customer is being created, its GUID will be returned in the CustomerGuid field. Thumbnail URL will return 404 until the thumbnail is generated. If notification URL was set, a message will be sent once the image is available at that URL. #### Example Response ```json { "Success": true, "ContextInfo": { "ErrorList": [] }, "ApiResult": { "CustomerGuid": "5db34416-0687-4a71-8a19-ff1a55205096", "JobId": "d123", "EditLink": "{{StoreUrl}}/{{StorefrontName}}/CF/DynamicProduct/StartEditor/1?orderProductId=12", "ThumbnailLink": "{{StoreUrl}}/{{StorefrontName}}/CF/FileCache/Get/1cd51455-f078-4f0b-ade3-4b82c870f614?name=Dynamic%20with%20Variables", "Details": { "ProductId": "1234", "ProductSku": "ProductSku", "ProductAttributes": { "Key": "Value" }, "Variables": [ { "VariableSetName": "Variable set name", "VariableItemName": "Variable item name", "Value": "value" } ] }, "ActionId": "ed3e783b-c652-4adc-9bbd-e476cddf6cee" } } Validation and processing failures are also answered with 200: Success is false and ContextInfo.ErrorList lists the errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /thumbnail/getstatus/{actionId}` *(deprecated)*

**Get thumbnail status (deprecated)** — operationId `Thumbnail_GetThumbnailStatus`

Gets the status of a thumbnail generation action. The actionId parameter is required to identify the specific action.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `actionId` | path | yes | `string(uuid)` | The unique identifier (GUID) of the thumbnail action to check status for. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoImmediateActionRecordDisplayModel`](infigo-api-schemas.md#infigoimmediateactionrecorddisplaymodel) | Record found successfully and details about it |
| 404 | `string` | Action with provided it not found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiThumbnailRequest`, `InfigoApiThumbnailResponse`, `InfigoImmediateActionRecordDisplayModel`
