# Official Infigo Docs — Local Library Index

Harvested from `academy.infigo.net` (Infigo Academy) + `infigosoftware.zendesk.com` (Help Desk). All docs are public-facing tutorials, articles, FAQs, or developer references. 38 files total.

Grouped by topic. One-line hook per doc.

---

## Pricing Scripts (Generic + Custom)

- [Generic Pricing Script | The Basics](generic-pricing-script-basics.md) — `pricing-script, generic-pricing-script, csv, basics` — Foundational walkthrough: attach script to product variant, build CSV, upload to Global Additional Data; default error price = £10,000; trailing comma on last config line breaks scripts.
- [Generic Pricing Script | Tiered Pricing](generic-pricing-script-tiered.md) — `pricing-script, tiered-pricing, debug-mode` — Multiple CSV rows per attribute combo (one per quantity tier); `useTierPrice:true`, `debugMode:true`, Test button on variant page.
- [Generic Pricing Script | Multi-part CSV Pricing](generic-pricing-script-multipart-csv.md) — `pricing-script, performance, multi-part-csv` — Split CSVs >1000 entries across a subdirectory using `subDirectory`, `baseFileName`, `separator`, `splitMapping`; set `filePath:""`.
- [Generic Pricing Script Overview | Time-Saving Toolbox](generic-pricing-script-overview-toolbox.md) — `pricing-script, time-saver` — One CSV in Global Additional Data can drive many products; swap CSV to bulk-update all attached products.
- [Pricing Script Examples](pricing-script-examples.md) — `pricing-script, examples` — Live sample storefront at training.infigosoftware.com/pricingscripts.
- [Pricing Script Interface Documentation](pricing-script-interface-documentation.md) — `pricing-script, api-ref, typescript` — Dev reference at infigo-official.github.io/types-for-pricing-scripts + NPM types package for custom-script IntelliSense.
- [Pricing Scripts (Category Index)](pricing-scripts-category-index.md) — `pricing-script, navigation` — Curated reading order for the 6 pricing-script articles on Academy.

## Built-in Pricing (no scripts)

- [Quantity Based Pricing](quantity-based-pricing.md) — `pricing, tier-pricing, unit-price` — Quantity-tier setup via UI; price entered as order-line total (engine divides by quantity for unit display); set minimum basket qty to lowest tier.
- [Enhanced Tier Pricing with Attribute-Based Grouping](enhanced-tier-pricing-attribute-grouping.md) — `pricing, share-tiers, cart` — "Share Tiers on Cart" sums quantities across multi-line cart instances (same product, same product + attrs, or same product + selected attrs).
- [Rounding adjustment on pricing](rounding-adjustment-on-pricing.md) — `pricing, rounding, gotcha` — Banking vs Commercial rounding; **DISABLE rounding when using Quantity Based Pricing** or cart formatting breaks.
- [How to Control Pricing Visibility by Viewer](pricing-visibility-control.md) — `pricing, visibility, settings` — Bulk-hide all pricing via toggle; per-user-type hiding requires Infigo Support.
- [Setting Up Department-Specific Pricing](department-specific-pricing.md) — `pricing, departments, discounts` — Use a 100% discount with department-requirement, NOT a separate pricing system — head office free, stores pay normally.

## REST API

- [Order line attribute values via API](api-order-line-attributes.md) — `api, orderlineitem, product-attributes, checkout-attributes, variables` — Customer-entered values live in 3 places: line `ProductAttributes`, line `Variables` (editor fields), order-level `CheckoutAttributes` (on `order/detail/{id}`). `orderlineitem/get` takes a job id, not an order number.

## ConnectID / printIQ Integration

- [Connect: printIQ (Overview)](connect-printiq-overview.md) — `connectid, printiq, mapping, sync` — Canonical integration doc: plugin setup, customer/product/shipping mapping, tax-code matching, additional reference fields, status-update webhooks, POD/stock sync, live inventory + pricing.
- [Connect: printIQ FAQ](connect-printiq-faq.md) — `printiq, faq, troubleshooting` — Stock products do NOT support Additional Reference Field Mapping (POD only); use Notes field as workaround. Teaser pages can't show printIQ prices. 1:1 customer-to-external-ID only.
- [Connect: printIQ Product Sync](connect-printiq-product-sync.md) — `printiq, product-sync, master-storefront` — Master Storefront relay for multi-storefront sync; `MASTER_` prefix on template products/categories; v1 base64 token required for sync.
- [Connect: printIQ Custom Quoting](connect-printiq-custom-quoting.md) — `printiq, custom-quoting, attributes` — Custom UI builds GetPrice JSON without per-combination SKUs; 4-level inheritance hierarchy (variant > combo > attribute > attribute value).
- [Why are my PrintIQ shipping methods showing duplicates at checkout](printiq-shipping-duplicates.md) — `printiq, shipping, fixed-rate` — Disable Fixed Rate Shipping when using printIQ-rated shipping; OR enable `LegacyUseActiveShippingMethodsFiltering` + per-method `FixedRateIsActiveShippingMethodId{ID}` toggles.

## MegaEdit / VDP

- [Introducing the MegaEdit editor interface](megaedit-editor-interface.md) — `megaedit, editor, basics, bleed` — UI tour: Back/Menu, canvas switcher, snap modes, page-bleed black-and-red boxes, left tabs (Fields/Images/Pages/Tools).
- [How to Apply MegaEdit Variables](megaedit-variables-applying.md) — `megaedit, variables, cross-product` — Same variable set on multiple products = linked field values + thumbnails; apply text styling BEFORE saving as default or thumbnails won't reflect it; interlinked session = basket items keep old values.
- [Prepopulate Data Script (MegaEdit)](prepopulate-data-script-megaedit.md) — `megaedit, scripts, personalization` — Fill text/barcode/image fields from the customer account; per-field data type stored as a `prepopulate_*` tag; Custom1–3 via tags; avatar for images; refilled on every load (customer edits don't stick).
- [MegaScripts: Form-to-Order Automation](megascripts-form-to-order.md) — `megascripts, api, automation` — Turn an HTML form submission into an Infigo order (no login, no checkout); JSON config maps form fields to customer + order data via `${...}` placeholders.

## MultiPart Products (Upload + Batching)

- [Multi-version product ordering with Multipart Upload](multipart-versioning-bg050.md) — `multipart, versioning, batch, spo` — **Infigo's native batch flow**: "Enable versioning" on MultiPart variant; N versions per cart line with their own quantities + PDFs; total qty drives tier pricing; each version becomes a separate SPO job.
- [Infigo MultiPart Product Config Builder](multipart-config-builder.md) — `multipart, xml, parts, preview` — UI tool that generates MultiPart XML config — global settings (preview mode, editor mode, page numbers), localization, advanced 3D/flipbook previews, Parts definitions.

## Product Attributes

- [Product Attributes](product-attributes.md) — `product, attributes, control-types` — Two-step model: create attribute group at Catalogue > Attributes, then attach to product variant with prompt + control type. File upload supports jpg/jpeg/png/gif/bmp/pdf/csv/txt/tiff/tif/xls/xlsx/ai.
- [Product Attribute Grouping](product-attribute-grouping.md) — `product, attributes, html, css` — Wrap related attributes in a single `<div>` for CSS targeting; one group per attribute per product; group display order = lowest member display order.

## Customers / Bulk Ops

- [Customer CSV Bulk Import](customer-csv-bulk-import.md) — `customers, csv, bulk-import` — Bulk create/update customers via CSV; column headers case-sensitive; Departments and Regions must exist on system first; double-quote in passwords must be escaped (`"test""*2"`).
- [Product bulk import via Excel](product-excel-bulk-import.md) — `products, excel, bulk-import, categories, static-pdf, stock` — ProductId blank = create, present = update; CategoryIds are numeric; exact `ProductType` strings; StaticPDF imports with no asset, so placeholders can go in before artwork exists.
- [Restrict categories/products to certain customers (Access Permissions)](access-permissions-restrict-by-department.md) — `access-permissions, acl, departments, visibility` — Configuration > Settings > Access Permission Settings: Enabled + Default Is Allowed = False; grant per Department at Catalogue > Access Permission > Setup. Categories/Products only; content pages untested.
- [Header dropdown that follows categories automatically](header-automatic-categories-dropdown.md) — `header, navigation, categories` — Header Item - Automatic Categories lists categories with Show on Home Page ticked; hand-built dropdowns go stale.
- [Import or Reset Customer Budgets with CurrentBudget Column](customer-budget-csv-import.md) — `customers, csv, budgets, ledger` — Add `CurrentBudget` column to customer-import CSV; choose Replace/Add/Ignore at upload time; writes ledger entries.

## Budgets

- [Creating and Using Budgets](budget-creating-and-using.md) — `budgets, credit, per-user` — Budget = credit on an INDIVIDUAL user (Budgets tab); **gotcha:** default behaviour charges the overspend to another method — not a hard cap unless you enable "sufficient budget" enforcement.
- [Budget Manager Workflow](budget-manager-workflow.md) — `budgets, budget-manager, enforcement` — Request-and-approve top-ups; assign budget manager (admin, 1 per user); unhide PrePay tab; **tick "Checkout allowed only with sufficient budget" = the hard cap.**
- [Budget Management (extended)](budget-management-extended.md) — `budgets, megascript, department, cron` — **Per-group budgets:** Budgets MegaScript auto-tops-up by Department ID on a cron; TopUpOnly/TopUpTo/TopUpStrict; one instance per department; support must install the script. Still per-user, NOT a shared pot.

## Output / Hotfolders / Sync

- [Infigo Sync FAQs](infigo-sync-faqs.md) — `infigo-sync, hotfolder, filename, status-update` — **CRITICAL filename rule:** files must START with `%TypeLetter%_%OrderID%_%JobID%_` for SPO status updates. Polls every 30s minimum. Windows-only (Mac requires VM).
- [Understanding Storefront-Based Hotfolder Configuration](storefront-based-hotfolder-config.md) — `hotfolder, multi-storefront, admin` — Platform-level "Enable Hotfolders Per Storefront" toggle isolates hotfolder matching to active storefront only. New platforms default ON; existing platforms with orders default OFF (Legacy/Shared).

---

## Release Notes

- [Infigo Release Notes – September 2026](infigo-release-notes-2026-09.md) — `release-notes, megaedit, svg, custom-name, printiq, api, duplicate-job, search` — MegaEdit SVG Shape field (MegaEdit script); custom names on all product types + product-attribute link to order line; PrintIQ "Mark artwork as submitted on quote acceptance"; DuplicateJob API any state; page builder; Search Terms; tag-filter AND mode; CDN/WebP; login IP audit.
- [Infigo Release Notes – August 2026](infigo-release-notes-2026-08.md) — `release-notes, mex, job-ticket, fit-to-box, promo-code, customer-csv-import, api` — Job Tickets/Invoices/Packing Slips as Invent-built MEX templates; Fit Width by Tracking; non-printing preview fields; PrintIQ promo-code passthrough; Language/Currency import columns; deferred-payment + budget APIs; "Use paged PDF media" perf.
- [Infigo Release Notes – July 2026](infigo-release-notes-2026-07.md) — `release-notes, justify, mex, reorder, printiq-sync, megascript, openapi, attribute-combinations, mfa` — Reorder blocked after output replaced; MegaEdit Justify (in MEX, not with Fit to Box); 2-way PrintIQ companies/contacts sync; payment method on API/Megascript orders; OpenAPI 3.0 docs; Generate combinations; MFA; combined job-ticket downloads.
- [Infigo Release Notes – June 2026](infigo-release-notes-2026-06.md) — `release-notes, megaedit-grid, customers, connect-flow, easypost` — MegaEdit snap grid (fires scripting events); inactive-customer deactivation; full-name + field length limits; Connect Flow GenericJobFiles; EasyPost customs.
- [Infigo Release Notes – May 2026](infigo-release-notes-2026-05.md) — `release-notes, invent, batch, regex, printiq, attribute-combinations, departments` — Invent batch Regex Text Manipulations; PrintIQ delivery dates at checkout; attribute-combination CSV import/export; customer-created departments; email-domain registration rules.
- [Infigo Release Notes – April 2026](infigo-release-notes-2026-04.md) — `release-notes, printiq, job-title, approvals, shipping` — PrintIQ "Job Title value" (none/custom name/product name); department-level approvers; shipping by country; processing fee on full total.
- [Infigo Release Notes – March 2026](infigo-release-notes-2026-03.md) — `release-notes, invent, custom-data, batch, non-batch-output-mode, multipart` — Invent dropdowns fed from admin Custom Data (see 07-invent/invent-centrally-managed-dropdowns.md); MegaEdit batch CSV rework + Non-Batch Output Mode; per-part multipart PDFs; original artwork download.
- [Infigo Release Notes – February 2026](infigo-release-notes-2026-02.md) — `release-notes, insights, kits, inventory, departments` — Insights dashboards in storefront; kit child attributes; attribute inventory on teasers; searchable departments; EU VAT required.
- [Infigo Release Notes – January 2026](infigo-release-notes-2026-01.md) — `release-notes, pricing-script, tier-pricing, delivery-date` — Pricing scripts recalculate tier tables per attribute; Production Offset attribute; curated Sort-by; Direct Response MIS; TaxJar nexus; Accept.Blue.
- [Product-page 'Cannot use the form value for attributes' Setup log](product-page-attribute-combination-setup-log.md) — `logs, product-attributes, attribute-combinations, crawler` — Setup-level diagnostic from the attribute-combination AJAX lookup; first hit was the Meta crawler (meta-externalagent, 57.141.x.x); textbox attributes never match combinations.
- [Cart 500 + 'Selected quantity is not available' from unpublished products](cart-unpublished-product-500-quantity-error.md) — `cart, unpublished-product, 500, quantity, add-to-cart` — Unpublished products left in customer carts 500 the cart and surface as a misleading quantity error on add-to-cart; triage by impersonating and opening /cart.
- [Product-page download button: File element opens in a new tab](content-template-file-element-download.md) — `content-templates, builder-platform, file-element, getfile, openPreviewMode` — Builder (Platform) File element links `GetFile?...openPreviewMode=True` → `Content-Disposition: inline` (new tab); `False` → `attachment` (real download). Not a browser setting. GetFile is public with no login.

## Coverage gaps / known issues

- The **Prepopulate Data Script** page had a large base64 image embedded that exceeded fetch limits — the original summary was written from search snippets. **Re-harvested 2026-11-11** from the article as rewritten 16 Oct 2026: fetch with curl, then strip `data:…;base64` strings before reading.
- **MegaEdit Crash Course (IV_#Intro_002)** and the **MegaEdit category landing page** were not in the WebFetch provenance set (search returned only as a result, no direct fetch path) — would need a fresh search round to capture.
- **Infigo Megascripts Documentation** (academy.infigo.net/c/266) — only fetched one sample script (Form-to-Order); the full Megascripts reference category was not crawled.
- **API Documentation** (academy.infigo.net/c/262): links to the docs app at api.public.infigosoftware.rocks. The raw OpenAPI YAML is at `https://api-lambda.public.infigosoftware.rocks/openapi`; grep that file directly. See [api-order-line-attributes.md](api-order-line-attributes.md). **Full converted reference now in [`../08-infigo-api/`](../08-infigo-api/_INDEX.md).**
- **Infigo Sync install / setup guide** (`/p/488` and `/p/1462`) — referenced by FAQ doc but not separately fetched.
- The Connect: printIQ overview's "Custom Quoting" and "Data sent to IQ" sections are summarized at high level — full custom-quoting JSON schema is on the dedicated Custom Quoting tutorial page.
