# HANDOFF — infigo-hacks

**Updated:** 2026-12-17 14:50 CST · **Branch:** `docs/closeout-2026-12-17-storefront` (off `main` 762d2b4, after PRs #18 and #19 merged) · repo is PUBLIC
**State:** closeout committed locally; push + PR pending owner OK · memory updated

## Next steps
1. **Upload the new-storefront import 7** (SKU → Short Description, tracker descriptions) from the customer Drive `Product Imports\` folder, then spot-check one flyer page (the download button must still be there) and one promo page. Memory: the new-storefront build file (see MEMORY.md index).
2. **Set the ConnectID on the published rep-magnet product.** `Mis.PrintIQ` is empty, so orders won't reach PrintIQ. The owner needs to name the PrintIQ product first.
3. Click the header's new "Insurance Coverage Materials" link. The slug was guessed from the pattern; if it 404s, paste the real category URL into the header template.

## Open loops
- [ ] New storefront: import 7 upload, the magnet ConnectID, and a live check of the header Insurance link. The owner chose to keep the tracker's typos verbatim (3 product descriptions). Memory: the new-storefront build file (see MEMORY.md index).
- [ ] Static-product intake: preflight, then the ConnectID quote, then building the Infigo static products (carried 2x). Memory: `static-product-intake-2026-12.md`.
- [ ] Lookbook: decide binding (pad to a multiple of 4 in prepress, or tell stores to remove looks in sets) and per-page pricing before the real product is built (carried 3x). Memory: `lookbook-page-removal.md`.
- [ ] Send the name-badge customer the Flex product note (CSV column **Matchup**, sample-CSV download verified) (carried 4x). Memory: `big-ticket-name-badge-flex.md`.

## Gotchas
- Public repo. Before every commit, grep the staged diff for personal names, shop name, client names, storefront URLs, order/job ids, and `G:\` or `C:\Users` paths. Memory: `infigo-hacks-repo-is-public.md`.
- The canonical CSS override for the new storefront is now the file dated 2026-12-17 in the customer brand folder (live, verified). Edit that file, not the older split files.
- The header editor strips empty `<i>` icon tags. Draw header icons in CSS instead (`docs-library/01-official-infigo/header-automatic-categories-dropdown.md`).
- A Python with openpyxl is `"/c/Program Files/Python312/python" -E`. `-I` hides the user site-packages, and `py -V:3.12` fails from Git Bash.

## Pointers
- Memory: `static-product-intake-2026-12.md`, `infigo-hacks-repo-is-public.md`
- `ROADMAP.md`, the Now section's new-storefront entry
- `docs-library/01-official-infigo/header-automatic-categories-dropdown.md`

## Log
- 2026-12-17 14:50 — New storefront: built import 7 (SKU into Short Description, tracker descriptions); found the magnet ConnectID gap; made the Admin category tile; corrected the header dropdown (+Insurance); CSS header icons uploaded and verified live. Doc note on the header dropdown and icons.
- 2026-12-04 — Static-product intake: sized 27 supplied PDFs into 9 groups from their page boxes for the CSR's ConnectID quote; flagged 5 no-bleed groups. Full preflight not yet run.
- 2026-12-03 14:10 — Lookbook page removal: generated an 8-page test MEX, found that customer delete needs Min Pages below the page count, owner verified live. Doc note merged (PR #14, closeout PR #15).
