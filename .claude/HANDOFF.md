# HANDOFF — infigo-hacks

**Updated:** 2026-12-03 14:10 CST · **Branch:** `docs/closeout-2026-12-03-lookbook` (off `main` 44c9d28, after PR #14 merged) · repo is PUBLIC
**State:** closeout committed; push + PR pending owner OK · memory updated

## Next steps
1. **Check the lookbook output PDF.** On the test product (Min Pages below 8), delete LOOK 3, add to basket, and download the print PDF. Confirm it has 7 pages and LOOK 3 is gone. Test MEX: `Downloads/Lookbook-PageRemoval-Test_v-02.mex`.
2. Reply to the lookbook customer: yes, stores can remove pages before ordering. Raise saddle-stitch multiples of 4 and whether price drops per page.
3. Review and merge the closeout PR for `docs/closeout-2026-12-03-lookbook` (ROADMAP entry, this handoff). Only the owner merges.

## Open loops
- [ ] Lookbook: decide binding (pad to a multiple of 4 in prepress, or tell stores to remove looks in sets) and per-page pricing before the real product is built — memory `lookbook-page-removal.md`
- [ ] Send the name-badge customer the Flex product note (CSV column **Matchup**, sample-CSV download verified) (carried 2x) — memory `big-ticket-name-badge-flex.md`

## Gotchas
- Public repo. Before every commit, grep the staged diff for personal names, shop name, client names, storefront URLs, order/job ids, `G:\` / `C:\Users` paths. Memory `infigo-hacks-repo-is-public.md`.
- MegaEdit page delete is controlled by admin Product Properties → Min Pages, not the MEX. A MEX import does not set it.
- `Downloads/Lookbook-PageRemoval-Test_v-01.mex` is superseded (missing "Page X of 8" line). Delete it by hand.
- `*.pdf` and `*.mex` are blanket-ignored. Commit author must be the GitHub noreply address.

## Pointers
- `docs-library/04-megaedit/megaedit-customer-page-deletion.md`
- Memory: `lookbook-page-removal.md`, `infigo-hacks-repo-is-public.md`
- `ROADMAP.md` (public): Now / Next / Later

## Log
- 2026-12-03 14:10 — Lookbook page removal: generated an 8-page test MEX (`mexgen new`), found that customer delete needs Min Pages below the page count, owner verified live. Doc note merged (PR #14).
- 2026-11-25 15:40 — Owner closed the multi-location business card loop (carried 4x). v3 stands as the release candidate.
- 2026-11-25 15:30 — Name badge made event-agnostic: new Flex product with a free-text `[#Matchup#]` column. Import-verified from the site PDF.
