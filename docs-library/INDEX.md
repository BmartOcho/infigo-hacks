# Infigo Docs Library — Master Index

270 harvested docs + a 34-file generated API reference (`08-infigo-api/`) organized by category. Per-folder `_INDEX.md` files have the full list; this file is the entry point with cross-cutting topic pointers and a "start here" shortlist.

See `_FORMAT.md` for the per-doc file format.

## Categories

| Folder | Docs | Scope |
|---|---|---|
| [`01-official-infigo/`](01-official-infigo/_INDEX.md) | 44 | academy.infigo.net, infigo.net, official blog/KB |
| [`02-printiq/`](02-printiq/_INDEX.md) | 21 | PrintIQ docs, GetPrice API, IQconnect, Connect: printIQ from the PrintIQ side |
| [`03-connectid/`](03-connectid/_INDEX.md) | 9 | Connect: printIQ plugin from the Infigo side — kinds handling, mappings, FAQ |
| [`04-megaedit/`](04-megaedit/_INDEX.md) | 86 | MegaEdit VDP editor — every Academy MegaEdit / dynamic / series / variables / multipart / 3D / Chameleon / media album / custom data article, plus batch CSV, scripts config, Item.* properties |
| [`05-community/`](05-community/_INDEX.md) | 19 | PrintPlanet, Capterra, GitHub type defs, podcasts, YouTube |
| [`06-third-party/`](06-third-party/_INDEX.md) | 21 | Partner blogs, trade press, case studies, competitor comparisons |
| [`07-invent/`](07-invent/_INDEX.md) | 70 | Invent InDesign plugin — every Academy Invent / Invent Logic / Invent Series / dynamic Invent article, install, Setup tab, exporting, FAQ |
| [`08-infigo-api/`](08-infigo-api/_INDEX.md) | 34 | Infigo REST API — generated from the public OpenAPI 3.0 spec: 32 per-area endpoint docs, all 218 schemas, auth/rate limits, raw `infigo-openapi.yaml` |

## Start here — highest-relevance docs by topic

### Building apps against the Infigo REST API
- `08-infigo-api/_INDEX.md` — entry point; endpoints grouped by workflow
- `08-infigo-api/infigo-api-auth-and-rate-limits.md` — Basic auth (token as username), 50 req / 10 s
- `08-infigo-api/infigo-api-order.md` + `infigo-api-orderline-item.md` — order pull, status, output, job tickets
- `08-infigo-api/infigo-api-catalog-v2.md` — product catalog (prefer V2)
- `08-infigo-api/infigo-api-ssourl.md` / `infigo-api-ssocookie.md` — SSO into a storefront
- `08-infigo-api/infigo-api-schemas.md` — every request/response model
- `08-infigo-api/infigo-openapi.yaml` — raw spec for codegen / Postman
- `01-official-infigo/api-order-line-attributes.md` — known gap: `ProductAttributes` comes back empty

### Batch / cart multiplication (a recurring trap)
- `04-megaedit/megaedit-pricing-script-item-properties.md` — Item.IsBatch / NumberOfRecords / BatchTiers + the unit-price-only rule
- `04-megaedit/megaedit-batch-csv-upload.md` — two-switch requirement (CSV source + Standard Batch Script)
- `03-connectid/connectid-kinds-handling.md` — Kinds Handling / Records-per-Kind setting
- `03-connectid/connectid-preventing-duplicate-artwork.md` — Post Artwork Logic + QQADAKey plumbing
- `01-official-infigo/multipart-versioning-bg050.md` — Infigo-native equivalent of kinds/records flow

### Pricing scripts (Generic Pricing Script + custom)
- `01-official-infigo/generic-pricing-script-basics.md`
- `01-official-infigo/generic-pricing-script-tiered.md`
- `01-official-infigo/generic-pricing-script-multipart-csv.md`
- `01-official-infigo/generic-pricing-script-overview-toolbox.md`
- `01-official-infigo/pricing-script-interface-documentation.md`
- `01-official-infigo/pricing-script-examples.md`
- `05-community/github-infigo-pricing-script-types.md` — TypeScript defs + 4 paste-ready scripts

### ConnectID / PrintIQ integration
- `03-connectid/connectid-printiq-overview.md` — master reference
- `03-connectid/connectid-printiq-faq.md` — production gotchas
- `02-printiq/printiq-getprice-live-pricing.md` — GetPrice flow
- `02-printiq/connect-printiq-basic-setup.md` — credentials + plugin setup
- `02-printiq/connect-printiq-mapping-products.md` — SKU / attribute-combination mapping
- `02-printiq/connect-printiq-custom-quoting-config.md` — JSON config to escape SKU explosion
- `02-printiq/connect-printiq-other-config.md` — Order Submission (independent vs appended quote)
- `02-printiq/printiq-v49-release-notes.md` — GetPrice/AcceptQuote v49 extensions
- `01-official-infigo/infigo-release-notes-2026-08.md` — Aug 2026: MEX job-ticket templates, Fit-to-Box tracking, promo-code → PrintIQ, import Language/Currency, paged PDF media
- `01-official-infigo/infigo-release-notes-2026-09.md` — Sep 2026: PrintIQ "Mark artwork as submitted on quote acceptance" (auto-PO), default Connect plugin, custom names on all product types

### MegaEdit feature coverage (what a MEX can do, and where each setting lives)
- `07-invent/megaedit-crash-course.md` — which features travel inside the MEX vs live only in MegaEdit admin
- `04-megaedit/megaedit-problem-solvers-getting-started-and-editor-how-tos.md` — dense compendium of editor settings
- `04-megaedit/megaedit-problem-solvers-canvas-layouts-and-output.md` — canvas, layouts, output
- `04-megaedit/megaedit-problem-solvers-megascripts-form-builder-and-data.md` — scripts, Dynamic Form Builder, data
- `05-community/types-for-megaedit-api.md` — the full editor scripting API (field types, properties, events)
- `05-community/types-for-megascript-api.md` — Megascript API (DynamicProduct read/write/impress)
- `04-megaedit/multipart-problem-solvers.md` + `an-overview-of-the-multipart-config-page.md` — multipart lives in product XML config
- `04-megaedit/an-overview-of-3d-preview-configuration.md` — 3D preview (product settings, not MEX)
- Capability matrix with MEX shapes lives in the private mexgen-agent repo (`CAPABILITIES.md`)

### Invent (InDesign plugin → MEX → MegaEdit)
- `07-invent/invent-overview.md` — handoff model + category index
- `07-invent/invent-variable-logic.md` — conditional rules engine (Conditions + Actions, if/elseif/else). **Form-driven only — does NOT fire on CSV batch upload**
- `07-invent/invent-setup-tab.md` — Setup tab (5 sub-tabs); Scripts/Hardcoded Scripts fields are undocumented in Academy
- `07-invent/invent-faqs.md` — Master Pages static-only, rectangle frames only, batch+Invent integration gap acknowledged
- `07-invent/invent-export-package.md` — Export tab flow, validation gotchas
- `07-invent/invent-mex-export-troubleshoot.md` — OneDrive/Dropbox folders silently swallow exports
- `07-invent/invent-install.md` — Anastasiy / AEScripts Extension Manager flow
- `07-invent/logic-rules-json-schema.md` — Variable Logic = plain `logicRules[]` JSON in the MEX; SetValue lookup-table schema, ids not labels, generatable
- `07-invent/invent-centrally-managed-dropdowns.md` — Text Library fed from Admin → Custom Data (Mar 2026); candidate fix for location data baked into templates

### MegaEdit editor + scripts
- `04-megaedit/megaedit-overview.md`
- `04-megaedit/megaedit-customer-page-deletion.md`
- `04-megaedit/megaedit-scripts-config.md`
- `04-megaedit/megaedit-sync-inputs-to-attributes.md`
- `01-official-infigo/megaedit-editor-interface.md`
- `01-official-infigo/megaedit-variables-applying.md`
- `01-official-infigo/prepopulate-data-script-megaedit.md`
- `04-megaedit/megascripts-types-documentation.md`
- `05-community/github-infigo-megaedit-types.md`

### Tier pricing / variant pricing / rounding
- `01-official-infigo/quantity-based-pricing.md`
- `01-official-infigo/enhanced-tier-pricing-attribute-grouping.md`
- `01-official-infigo/department-specific-pricing.md`
- `01-official-infigo/rounding-adjustment-on-pricing.md`
- `01-official-infigo/pricing-visibility-control.md`

### Infigo monthly release notes (2026)
One file per month in `01-official-infigo/infigo-release-notes-2026-MM.md` (Jan–Sep). Source index: https://academy.infigo.net/c/553/2026. Items with the most impact on this shop:
- Sep — MegaEdit SVG Shape field (MegaEdit script); custom names + attribute link to order line; DuplicateJob API in any state
- Aug — job tickets/invoices/packing slips as MEX templates; Fit Width by Tracking
- Jul — reorder blocked after output replaced; MegaEdit Justify in MEX; payment method on API/Megascript orders; OpenAPI 3.0 reference
- May — Invent batch Regex Text Manipulations; attribute-combination CSV import/export
- Mar — Invent dropdowns from Custom Data; MegaEdit batch Non-Batch Output Mode
- Jan — pricing scripts can recalculate tier tables

### Real-world deployment context (case studies + reviews)
- `06-third-party/capterra-infigo-verified-reviews.md` — 17 admin reviews, named pain points
- `06-third-party/piworld-how-printers-win-with-w2p.md` — Talient case study + metrics
- `06-third-party/wtt-cober-print-on-demand-20pct-growth.md` — Cober deployment
- `06-third-party/aijourn-businesswire-infigo-2025-growth.md` — 2025 growth + LPi/Superior Packaging
- `05-community/printiq-aggregate-reviews.md` — PrintIQ review themes (back-end support weakness)

## Coverage gaps to revisit

Notes from the harvest agents on what couldn't be fetched cleanly:

- **Infigo Zendesk** (`infigosoftware.zendesk.com`) — JS-rendered SPA returns empty content via WebFetch. Academy.infigo.net covers most of the same ground.
- **Invent Scripts / Hardcoded Scripts fields** (Setup → Other in current plugin) — undocumented on Academy. 2023 Setup Tab article is stale. Behaviour must be confirmed empirically or via Infigo support.
- ~~**GitHub Pages type-def sites**~~ — resolved 2026-12-17: the repos were cloned and documented as `05-community/types-for-*-api.md`.
- **PrintIQ Zoho desk** (`printiq.zohodesk.com`) — gated. GetPrice/AcceptQuote full request/response schemas not available publicly.
- **PrintPlanet anonymous fetches** — modern UI returns near-empty HTML. Worth re-scraping with a login.
- **Reddit** — zero Infigo/MegaEdit/PrintIQ hits across r/printing, r/Printers, r/printshop, r/PrintTech. Demographic lives elsewhere.
- **Trade press JS-shells** — printweek.com, whattheythink.com, printAction.com, labelsandlabeling.com — content reconstructed from search snippets only.
- **Infigo Academy** — MegaEdit Crash Course now harvested (`07-invent/megaedit-crash-course.md`). Academy MegaEdit/Invent harvest 2026-12-17 (138 articles via curl): 130 notes, 8 gaps where the page holds only Loom/video embeds or no body — 3864 GS1 Barcodes in MegaEdit, 3866 Emulate User Mode, 3670 Chameleon Problem Solvers, 3930 roller banner build, 3932 QR label build, 4005 Invent Preview and Publish, 649 and 1141 webinars. Category `/c/266` (Megascripts) holds no articles, only a pointer to the types-for-megascript site; `/c/69` (Template Builder) lists nothing without login. API Documentation category and Infigo Sync guides still not harvested.

## Conventions

- Filenames: kebab-case
- Every file has front matter (see `_FORMAT.md`)
- Cross-references between docs use `[[other-doc-slug]]`
- Tags are lowercase, hyphenated, in a YAML array

## Workflow for grep

```bash
# Find every doc tagged with "batch"
grep -l "batch" docs-library/**/*.md

# Find every doc mentioning the cart multiplier
grep -lri "numberofrecords\|qty.*records\|cart.*multipl" docs-library/

# Which endpoint touches a field / model?
grep -n "ProductAttributes" docs-library/08-infigo-api/*.md

# Get just the high-relevance docs across all categories
grep -l 'relevance: "high"\|relevance: high' docs-library/**/*.md
```
