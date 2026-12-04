# HANDOFF — infigo-hacks

**Updated:** 2026-12-04 · **Branch:** `docs/closeout-2026-12-04-static-intake` (off `main` 589d55a, after PR #15 merged) · repo is PUBLIC
**State:** closeout committed locally; push + PR pending owner OK · memory updated

## Next steps
1. **Run the full preflight on the static-product intake.** It's read-only and covers all 27 PDFs: art-level bleed on the 5 no-bleed groups, a 0.125" safe zone, embedded fonts, RGB/spot colours, effective PPI (especially the 24x18 bandit signs), the 6-location card and tent sets differing only in name, QR and phone, and every QR scanning. Report by group. Source folder and group list: memory `static-product-intake-2026-12.md`. PyMuPDF runs on `py -3.13`, not with `-I`.
2. Give the CSR the size and spec table from memory for the ConnectID quote. The customer still has to supply stock, coating and quantities, say whether the bandit signs are 30 SKUs or 2-sided, and say whether the tents have a glue strip.
3. **Check the lookbook output PDF.** On the test product (Min Pages below 8), delete LOOK 3, add to basket, and download the print PDF. Confirm it has 7 pages. Test MEX: `Downloads/Lookbook-PageRemoval-Test_v-02.mex`.

## Open loops
- [ ] Static-product intake: preflight, then the ConnectID quote, then building the Infigo static products — memory `static-product-intake-2026-12.md`
- [ ] Lookbook: decide binding (pad to a multiple of 4 in prepress, or tell stores to remove looks in sets) and per-page pricing before the real product is built (carried 2x) — memory `lookbook-page-removal.md`
- [ ] Send the name-badge customer the Flex product note (CSV column **Matchup**, sample-CSV download verified) (carried 3x) — memory `big-ticket-name-badge-flex.md`

## Gotchas
- Public repo. Before every commit, grep the staged diff for personal names, shop name, client names, storefront URLs, order/job ids, `G:\` / `C:\Users` paths. Memory `infigo-hacks-repo-is-public.md`.
- Supplied PDFs where TrimBox = BleedBox = MediaBox have no bleed. Five intake groups are like this, and their art runs to the trim edge.
- Bandit signs: the PDF is 30 pages, about 10 headlines in 3 variants each, English and Spanish. Only page 1 has been viewed.
- MegaEdit page delete is controlled by admin Product Properties → Min Pages, not the MEX.

## Pointers
- Memory: `static-product-intake-2026-12.md`, `lookbook-page-removal.md`, `infigo-hacks-repo-is-public.md`
- `ROADMAP.md` (public): Now / Next / Later
- `docs-library/04-megaedit/megaedit-customer-page-deletion.md`

## Log
- 2026-12-04 — Static-product intake: sized 27 supplied PDFs into 9 groups from their page boxes for the CSR's ConnectID quote; flagged 5 no-bleed groups. Full preflight not yet run.
- 2026-12-03 14:10 — Lookbook page removal: generated an 8-page test MEX, found that customer delete needs Min Pages below the page count, owner verified live. Doc note merged (PR #14, closeout PR #15).
- 2026-11-25 15:40 — Owner closed the multi-location business card loop (carried 4x). v3 stands as the release candidate.
