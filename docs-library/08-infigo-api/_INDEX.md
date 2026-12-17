# 08-infigo-api — Infigo REST API reference

Generated 2026-12-17 from the public OpenAPI 3.0 spec behind https://api.public.infigosoftware.rocks/ (raw spec: `https://api-lambda.public.infigosoftware.rocks/openapi`, spec build 20234). 126 operations across 117 paths, 218 schemas.

- **Raw spec:** [`infigo-openapi.yaml`](infigo-openapi.yaml) — feed to codegen (openapi-generator, openapi-typescript, NSwag) or Postman import. Server URL is the placeholder `infigo.platform.url.com`; swap in the storefront host.
- **Auth / rate limits:** [infigo-api-auth-and-rate-limits.md](infigo-api-auth-and-rate-limits.md) — Basic auth, token as username; 50 req / 10 s per token.
- **Schemas:** [infigo-api-schemas.md](infigo-api-schemas.md) — every model; `grep -n '^### Name'`.
- **Version note:** the viewer shows the build of the platform you point it at (our storefront reported build 20185 on 2026-12-17); the generic spec is build 20234. An endpoint documented here may not exist yet on an older platform build — test before relying on it.
- **Regenerate:** `curl -sSL https://api-lambda.public.infigosoftware.rocks/openapi -o infigo-openapi.yaml`, convert YAML→JSON (PyYAML), then `python openapi_to_md.py spec.json 08-infigo-api YYYY-MM-DD` (script lives in this folder). Then rebuild this index by hand.

## Orders & fulfilment

- [Order](infigo-api-order.md) — api, openapi, order — 14 ops
- [OrderlineItem](infigo-api-orderline-item.md) — api, openapi, orderline-item — 17 ops, 1 deprecated
- [Job](infigo-api-job.md) — api, openapi, job — 2 ops
- [Batch](infigo-api-batch.md) — api, openapi, batch — 2 ops
- [HotFolder](infigo-api-hot-folder.md) — api, openapi, hot-folder — 2 ops
- [PrintLocation](infigo-api-print-location.md) — api, openapi, print-location — 2 ops
- [Download](infigo-api-download.md) — api, openapi, download — 1 ops
- [MisExternalRef](infigo-api-mis-external-ref.md) — api, openapi, mis-external-ref — 1 ops
- [InfigoOrderProduct](infigo-api-infigo-order-product.md) — api, openapi, infigo-order-product — 1 ops
- [Quote](infigo-api-quote.md) — api, openapi, quote — 5 ops

## Catalog & products

- [Catalog](infigo-api-catalog.md) — api, openapi, catalog — 17 ops
- [CatalogV2](infigo-api-catalog-v2.md) — api, openapi, catalog-v2 — 7 ops
- [ProductGroup](infigo-api-product-group.md) — api, openapi, product-group — 4 ops
- [Thumbnail](infigo-api-thumbnail.md) — api, openapi, thumbnail — 2 ops, 1 deprecated
- [Editor](infigo-api-editor.md) — api, openapi, editor — 4 ops
- [EditorV2](infigo-api-editor-v2.md) — api, openapi, editor-v2 — 1 ops
- [UploadLocation](infigo-api-upload-location.md) — api, openapi, upload-location — 3 ops
- [UploadCSV](infigo-api-upload-csv.md) — api, openapi, upload-csv — 1 ops
- [StorageFolder](infigo-api-storage-folder.md) — api, openapi, storage-folder — 1 ops

## Customers, storefronts & access

- [Customer](infigo-api-customer.md) — api, openapi, customer — 6 ops
- [CustomerV2](infigo-api-customer-v2.md) — api, openapi, customer-v2 — 1 ops
- [Department](infigo-api-department.md) — api, openapi, department — 2 ops
- [Budget](infigo-api-budget.md) — api, openapi, budget — 2 ops
- [Address](infigo-api-address.md) — api, openapi, address — 5 ops
- [AddressBook](infigo-api-address-book.md) — api, openapi, address-book — 7 ops
- [Storefront](infigo-api-storefront.md) — api, openapi, storefront — 10 ops
- [Capability](infigo-api-capability.md) — api, openapi, capability — 1 ops
- [Action](infigo-api-action.md) — api, openapi, action — 1 ops

## SSO & auth

- [Auth](infigo-api-auth.md) — api, openapi, auth — 1 ops
- [SSOCookie](infigo-api-ssocookie.md) — api, openapi, ssocookie — 1 ops
- [SSOUrl](infigo-api-ssourl.md) — api, openapi, ssourl — 1 ops
- [Account](infigo-api-account.md) — api, openapi, account — 1 ops, 1 deprecated
