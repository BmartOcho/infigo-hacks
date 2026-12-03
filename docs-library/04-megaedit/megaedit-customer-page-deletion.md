---
title: "Letting customers delete pages in MegaEdit — Min Pages must be below the template's page count"
source: "author-session"
type: "hack-note"
date: "2026-12-03"
tags: [megaedit, pages, product-properties, min-pages, max-pages, lookbook, multi-page]
relevance: "high"
---

## Problem
A customer wanted stores to remove lookbook pages (looks they don't carry) before ordering.
On a test product built from an 8-page MEX, the editor's Pages tab let the customer
**rearrange** pages but showed no way to **delete** one.

## Root cause / finding
Page deletion is not a MEX setting and not an Invent logic action. It is governed by
**Admin → product → Product Properties → Min Pages / Max Pages**. The editor will not let the
page count fall below Min Pages, so with Min = the template's page count, the delete
control never appears. Reordering is unaffected because it doesn't change the count.
[LIVE, 2026-12-03]: lowering Min Pages below 8 on the test product made delete work.

Things that are **not** where this lives (checked):
- The MEX: no export we hold carries any page add/delete switch. The only page-level
  behaviour flag is `<Behaviour><AllowClearPage>`, which empties a page, not removes it.
- Invent Variable Logic: Show/Hide/SetValue target fields and variables only, never pages.

## Fix
Product Properties → set **Min Pages** to the fewest pages a customer may end up with
(e.g. covers only) and **Max Pages** to the template's page count. Leave Book Layout off
unless needed — it forces a minimum of 2 and changes page behaviour.

## Caveats / open
- **Binding:** saddle-stitch needs a multiple of 4. MegaEdit has no observed "delete in
  steps of N" setting, so a store can produce an unbindable count — handle in prepress
  (pad blanks) or tell stores to remove looks in sets.
- **Pricing:** if price should drop with page count, use a page-count pricing script
  (Product Properties also has a per-page price tier).
- Not yet verified: that the output PDF omits the deleted pages (expected, but check one order).
- Test file: `mexgen new` 8-page Letter skeleton (cover, Look 1–6, back cover), art in page
  backgrounds, no fields — imported cleanly.

## Related
[[megaedit-editor-interface]] — https://academy.infigo.net/academy/p/308/megaedit-product-properties-idme_005
