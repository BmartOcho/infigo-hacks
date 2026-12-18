---
title: "Error Investigation in MegaEdit | ME_032"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1251/error-investigation-in-megaedit-me_032"
type: "tutorial"
date: "2024-06-04"
tags: [megaedit, error-debugging, output-creation, spo, field-id, troubleshooting]
relevance: "medium"
---

## Summary
How to locate the one artwork field that caused an output-creation failure. SPO (Shared Print Operations) reports the failing field's ID; MegaEdit's `Error debugging` menu item then highlights that field in the job's artwork so you can fix it.

## Key takeaways
- Start in SPO: expand the job showing the output creation failure error, go to the `Change Status` area; it shows extra details including the ID of the offending field when one field is the cause. Copy that field ID.
- In the Product section of the job in SPO click `Edit Job`; this launches MegaEdit on that job's artwork.
- In the editor: `Menu` > `Error debugging` > paste the field ID > click `Select`. The problem field is highlighted so you can modify it.
- After changing it, click `Save` to save changes to the job.
- Lives in: editor (job-level), driven from SPO. Only helps when the failure is attributable to a single field.

## Related
[[megaedit-overview]]
