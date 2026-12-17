---
title: "Infigo REST API — Catalog endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, catalog]
relevance: "high"
---

# Infigo API — Catalog

## Summary

17 operation(s) tagged `Catalog` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `GET /catalog/category` — List categories
- `POST /catalog/category` — Create category
- `GET /catalog/category/{id}` — Get category details
- `GET /catalog/product` — List products
- `POST /catalog/product/create` — Create product
- `POST /catalog/product/stock` — Update stock
- `POST /catalog/product/stockbysku` — Update stock by SKU
- `POST /catalog/product/synclocal` — Get product template sync status
- `POST /catalog/product/syncremote` — Check template needs upload
- `POST /catalog/product/update` — Update product
- `GET /catalog/product/{id}` — Get product details
- `POST /catalog/product/{id}/artwork` — Upload artwork
- `POST /catalog/product/{id}/delete` — Delete product
- `POST /catalog/product/{id}/image` — Upload product image
- `GET /catalog/product/{productId}/template` — Download artwork
- `GET /catalog/products/search` — Search products
- `GET /catalog/products/searchbysku` — Search products by SKU

## Endpoints

### `GET /catalog/category`

**List categories** — operationId `Catalog_ListCategories`

This operation returns a list of all root category identifiers available within the system.

| Status | Returns | Meaning |
|---|---|---|
| 200 | `integer`[] | List of category Ids |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/category`

**Create category** — operationId `Catalog_CreateCategory`

Creates a new category in the product catalog. Categories can be created as root-level categories or as sub-categories by providing a ParentCategoryId. New categories are automatically published and available for product assignment. The category hierarchy supports unlimited nesting depth. Use this to organize your product catalog structure. Related endpoints: CategoryList, CategoryDetails.

**Request body**: [`InfigoCreateCategoryRequest`](infigo-api-schemas.md#infigocreatecategoryrequest) — content types: `application/json`, `application/xml`

Category creation request containing name, description, and optional parent category for hierarchy placement.

| Status | Returns | Meaning |
|---|---|---|
| 200 | `integer` | The newly created category's unique identifier. |
| 500 | `string` | Server error occurred during category creation. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `GET /catalog/category/{id}`

**Get category details** — operationId `Catalog_GetCategoryDetails`

Get detailed information for a category within the system

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Category id |
| `thumbnailSize` | query | no | `integer` | Optional width of the thumbnail image |
| `previewSize` | query | no | `integer` | Optional width of the preview image |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoCategoryInfo`](infigo-api-schemas.md#infigocategoryinfo) | Category details |
| 404 | `string` | No category with the provided Id was found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /catalog/product`

**List products** — operationId `Catalog_ListProducts`

Returns a list of all product identifier in a category or available in whole the system

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | query | no | `integer` | Category identifier. If set, only products from that category are returned. Otherwise, all products are returned. |
| `groupId` | query | no | `integer` | Group identifier. If set, only products from that group are returned. Otherwise, all products are returned. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `integer`[] | List of product ids |
| 404 | `string` | No category was found by supplied Category identifier |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/product/create`

**Create product** — operationId `Catalog_CreateProduct`

Creates a new product in the catalog. The product can be created from scratch or based on an existing product by providing CreateFromProductId. The request supports setting basic product information (name, description, SKU), pricing, shipping options, quantity constraints, category assignments, product tags, tier pricing, and product attributes. After successful creation, use the UploadPdf endpoint to attach artwork templates. Related endpoints: UpdateProduct, DeleteProduct, ProductDetails, UploadPdf.

**Request body**: [`InfigoCreateProductRequest`](infigo-api-schemas.md#infigocreateproductrequest) — content types: `application/json`, `application/xml`

Product creation request containing all product details including name, price, categories, attributes, and tier pricing.

| Status | Returns | Meaning |
|---|---|---|
| 200 | `integer` | The product was successfully created, and the product ID will be provided in the response. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 404 | `string` | If the reference provided in the request is not found, the response should contain a detailed error message. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/product/stock`

**Update stock** — operationId `Catalog_UpdateStock`

Updates the stock quantity for a product. Supports both relative adjustments (add/subtract from current stock) and absolute adjustments (set to specific value) based on the IsAbsoluteAdjustment flag. For products with attribute-based inventory management, you can specify attribute combinations to update specific variant stock. The response includes success status and any error details if the operation fails. Related endpoints: UpdateStockBySku, ProductDetails.

**Request body**: [`InfigoUpdateStockQuantityModel`](infigo-api-schemas.md#infigoupdatestockquantitymodel) — content types: `application/json`, `application/xml`

Stock quantity update request containing ProductId, StockValue, and optional attributes for attribute-based inventory.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoUpdateStockQuantityResultModel`](infigo-api-schemas.md#infigoupdatestockquantityresultmodel) | Stock update result containing success status and any error information. Validation and server failures are also answered with 200: Success is false and ContextInfo.ErrorList lists the errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/product/stockbysku`

**Update stock by SKU** — operationId `Catalog_UpdateStockBySku`

Updates stock quantity for a product identified by SKU (Stock Keeping Unit). This endpoint is designed for inventory management integrations where products are tracked by SKU rather than internal product IDs. Supports updating stock for both product-level inventory and attribute combination-specific inventory. The response includes details about which items were updated and any errors encountered. Use this endpoint when integrating with external inventory management systems, warehouse systems, or ERP platforms. Related endpoints: UpdateStockLevel, SearchProductsBySKU.

**Request body**: [`InfigoUpdateStockBySkuRequest`](infigo-api-schemas.md#infigoupdatestockbyskurequest) — content types: `application/json`, `application/xml`

Stock update request containing SKU identifier and quantity adjustment details.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoUpdateStockBySkuResponseModel`](infigo-api-schemas.md#infigoupdatestockbyskuresponsemodel) | Stock update response with details of updated items and any errors. |
| 500 | `string` | Server error occurred during stock update. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

### `POST /catalog/product/synclocal`

**Get product template sync status** — operationId `Catalog_GetProductTemplateSyncStatus`

Working in context of Infigo products, verify whether the products retrieved from the server have the same checksums for artworks as those on the client side.

**Request body**: [`InfigoProductTemplateSyncInfo`](infigo-api-schemas.md#infigoproducttemplatesyncinfo)[] — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoProductTemplateSyncInfo`](infigo-api-schemas.md#infigoproducttemplatesyncinfo)[] | Retrieve information about product templates from the server for the specified products. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/product/syncremote`

**Check template needs upload** — operationId `Catalog_CheckTemplateNeedsUpload`

Working in context of Infigo products, check whether the client-side template of an Infigo product is newer than the server's and should be uploaded.

**Request body**: [`InfigoProductTemplateSyncInfo`](infigo-api-schemas.md#infigoproducttemplatesyncinfo) — content types: `application/json`, `application/xml`

Parameter

| Status | Returns | Meaning |
|---|---|---|
| 200 | `boolean` | True when the client template's checksum differs from the server's and the server template was not updated after the client's timestamp, i.e. the client should upload its template. False when the checksums match, the server template is newer, or Catfish local sync (EnableCatfishLocalSync) is disabled. |
| 404 | `string` | No Infigo product with the supplied ProductId was found. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/product/update`

**Update product** — operationId `Catalog_UpdateProduct`

Updates an existing product in the catalog. The ProductId field is required to identify which product to update. Only the provided fields will be updated - omitted fields will retain their current values. This endpoint supports updating basic product information (name, description, SKU), pricing, shipping settings, category assignments, product tags, and product attributes. Changes are applied immediately and affect future orders. Related endpoints: CreateProduct, ProductDetails, DeleteProduct.

**Request body**: [`InfigoUpdateProductRequest`](infigo-api-schemas.md#infigoupdateproductrequest) — content types: `application/json`, `application/xml`

Product update request containing ProductId and fields to update. Only specified fields will be modified.

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string` | The product was updated. The body is the plain-text message "Product updated successfully". |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 404 | `string` | If the reference provided in the request is not found, the response should contain a detailed error message. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /catalog/product/{id}`

**Get product details** — operationId `Catalog_GetProductDetails`

Get detailed information for a product within the system

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Product id |
| `thumbnailSize` | query | no | `integer` | Optional width of the thumbnail image |
| `previewSize` | query | no | `integer` | Optional width of the preview image |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoProductInfo`](infigo-api-schemas.md#infigoproductinfo) | Product details |
| 404 | `string` | No product was found by supplied product id |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/product/{id}/artwork`

**Upload artwork** — operationId `Catalog_UploadArtwork`

Upload a PDF against an existing product

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Product id |

**Request body**: `object` — content types: `multipart/form-data`

| Status | Returns | Meaning |
|---|---|---|
| 200 | `boolean` | A success flag will be returned to indicate whether the artwork was attached successfully. |
| 404 | `string` | No product with provided ID was found |
| 415 | `string` | File is not a valid PDF |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/product/{id}/delete`

**Delete product** — operationId `Catalog_DeleteProduct`

Deleting a product from the system will not affect any orders that were placed with this product.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Product id |

| Status | Returns | Meaning |
|---|---|---|
| 204 |  | Product deleted with success |
| 404 | `string` | No product was found by supplied product id |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `POST /catalog/product/{id}/image`

**Upload product image** — operationId `Catalog_UploadProductImage`

Upload a image to an existing product

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `id` | path | yes | `integer` | Product Id |
| `clearExisting` | query | no | `boolean` | Remove all existing images before uploading a new one |
| `displayOrder` | query | no | `integer` | Product image display order |
| `seoName` | query | no | `string` | Image seo name |

**Request body**: `object` — content types: `multipart/form-data`

| Status | Returns | Meaning |
|---|---|---|
| 200 | `boolean` | The image was uploaded and attached to the product. The body is always true; failures are reported with an error status. |
| 400 | `string` | The uploaded file is not recognized as an image. |
| 404 | `string` | No product with the provided ID was found |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /catalog/product/{productId}/template`

**Download artwork** — operationId `Catalog_DownloadArtwork`

This will provide the Artwork file that was uploaded to an Infigo Product. Please note that only Infigo products are currently supported.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `productId` | path | yes | `integer` | Id of the Infigo product (the InfigoProduct record, not the catalog product id). |

| Status | Returns | Meaning |
|---|---|---|
| 200 | `string(binary)` | The artwork (PDF template) file of the Infigo product, sent as an attachment. |
| 404 | `string` | No **Infigo** product with the provided ID was found. The body is empty. |
| 405 | `string` | The Catfish local sync setting (EnableCatfishLocalSync) is disabled for the storefront. The body is empty. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /catalog/products/search`

**Search products** — operationId `Catalog_SearchProducts`

Searches for products in the catalog based on various criteria including keywords, category, price range, and tags. Supports pagination for handling large result sets. Search can be configured to look in product names, descriptions, and SKUs. Results can be sorted by various criteria including price, name, and creation date. Use this endpoint for building product listings, search functionality, and catalog browsing features. Related endpoints: ProductDetails, ProductList, SearchProductsBySKU.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `Order` | query | yes | [`InfigoProductSortingEnumString`](infigo-api-schemas.md#infigoproductsortingenumstring) | The sort order for results. Determines how products are ordered in the response. |
| `Keywords` | query | no | `string` | Search for a product keyword, with the default search scope in `Product Name`, and additionally based on the flags from the request in `SKU` and `Description`. |
| `CategoryId` | query | no | `integer` | The category ID to filter products by. When specified, only products in this category (and optionally its subcategories) are returned. Set to 0 or omit to search all categories. |
| `MinPrice` | query | no | `number(decimal)` | Minimum price filter. Only products with a price greater than or equal to this value will be included in results. |
| `MaxPrice` | query | no | `number(decimal)` | Maximum price filter. Only products with a price less than or equal to this value will be included in results. |
| `SearchOnlyFeaturedProducts` | query | no | `boolean` | When true, only returns products marked as 'featured'. Featured products are typically promoted or highlighted items. Default is false. |
| `SearchInDescription` | query | no | `boolean` | When true, includes product descriptions in keyword search matching. Enables finding products where keywords appear in the full description text. Default is true. |
| `SearchInSKU` | query | no | `boolean` | When true, includes product SKU codes in keyword search matching. Useful for finding products by their stock keeping unit identifiers. Default is true. |
| `SearchIncludePublished` | query | no | `boolean` | When set to true, this will exclusively return products with the Published flag. Unpublished products are hidden from customers. Default is true. |
| `TwoLetterLanguageIsoCode` | query | no | `string` | Perform a product search within the scope of a specific language. Uses ISO 639-1 two-letter language codes (e.g., 'en', 'de', 'fr'). When specified, searches localized product content. |
| `ProductTag` | query | no | `string` | If this is set, the query will exclusively return products that contain this tag. Product tags are keywords used for categorization and filtering. |
| `PageIndex` | query | no | `integer` | The zero-based page index for pagination. First page is 0. Default is 0. |
| `PageSize` | query | no | `integer` | The number of products to return per page. Controls result set size for pagination. Absent or 0 = the platform's maximum API page size. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoProductInfo`](infigo-api-schemas.md#infigoproductinfo)[] | Products that meet the specified search criteria. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

### `GET /catalog/products/searchbysku`

**Search products by SKU** — operationId `Catalog_SearchProductsBySku`

Searches for products and product attribute combinations by SKU (Stock Keeping Unit). This endpoint is optimized for inventory systems and integrations that identify products by SKU rather than internal IDs. Supports both exact match and partial match searches based on the ExactMatch flag. The response includes both product-level and attribute combination-level matches, making it useful for products with variant-specific SKUs. Related endpoints: SearchProducts, ProductDetails, UpdateStockBySku.

| Param | In | Required | Type | Description |
|---|---|---|---|---|
| `SKU` | query | yes | `string` | The SKU (Stock Keeping Unit) to search for. This is the unique product identifier used for inventory tracking and external system integration. |
| `Order` | query | yes | [`InfigoProductSortingEnumString`](infigo-api-schemas.md#infigoproductsortingenumstring) | The sort order for results. Determines how products are ordered in the response. |
| `IncludeAttributeCombination` | query | no | `boolean` | A flag that indicates whether to order based on attribute combinations or not. |
| `RequireExactMatch` | query | no | `boolean` | If enabled, this will execute an exact search; otherwise, it will perform a partial match. |
| `PageIndex` | query | no | `integer` | The zero-based page index for pagination. First page is 0. Default is 0. |
| `PageSize` | query | no | `integer` | The number of results to return per page. Controls result set size for pagination. |

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoSearchBySkuResponseModel`](infigo-api-schemas.md#infigosearchbyskuresponsemodel)[] | Products and attribute combinations that match the specified SKU criteria. Each result includes the entity type (Product or ProductAttributeCombination) and the corresponding data. |
| 400 | [`InfigoApiResponseObject`](infigo-api-schemas.md#infigoapiresponseobject) | Validation failed, response will include a list of errors. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |
| 500 | `string` | Internal server error |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoApiResponseObject`, `InfigoCategoryInfo`, `InfigoCreateCategoryRequest`, `InfigoCreateProductRequest`, `InfigoProductInfo`, `InfigoProductSortingEnumString`, `InfigoProductTemplateSyncInfo`, `InfigoSearchBySkuResponseModel`, `InfigoUpdateProductRequest`, `InfigoUpdateStockBySkuRequest`, `InfigoUpdateStockBySkuResponseModel`, `InfigoUpdateStockQuantityModel`, `InfigoUpdateStockQuantityResultModel`
