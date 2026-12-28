# Product-page download button: Content Template File element opens the PDF in a new tab

**Tags:** content-templates, builder-platform, file-element, download-button, product-page, full-description, getfile, openPreviewMode, content-disposition, digital-version

## Problem
We wanted a "Download digital version" button on a StaticPDF product page, with the PDF hosted on Infigo.
The built-in **File** content element works, but clicking it opens the PDF in a new browser tab
instead of downloading it. The new tab's own download button saves the right file.

## Root cause (with evidence)
The File element links to Infigo's file endpoint with `openPreviewMode=True`:

```
https://<storefront>/CF/Scales/GetFile?identifier=<guid>&contextId=<n>&openPreviewMode=True&noIndex=True
```

Response headers (checked with `curl -D -`, 2026-12-14):

| `openPreviewMode` | `Content-Disposition` |
|---|---|
| `True` (what the File element emits) | `inline; filename=<original name>.pdf` |
| `False` | `attachment; filename="<original name>.pdf"` |

So the new tab comes from the server header, not from a browser setting. Chrome's "Download PDFs instead
of opening them" setting only changes this on that user's own machine.

## Fix
**Build path (verified):**
1. Catalog → Products → edit the product → Product Info → **Full description**.
2. Switch the description to the Content Template editor and pick **Builder (Platform)**. That one offers
   the section and column layouts.
3. Add a Section → 1-column layout → **File** element. Upload the PDF, set the style to **Button with icon**
   and the text to "Download digital version".
4. Save. Test on the storefront as admin and while impersonating a customer.

**To force a real download (untested on a page):** link to the same `GetFile` URL with
`openPreviewMode=False`. One way is a **Button** element with that URL instead of the File element.
The File element may also have its own option for this; that hasn't been checked.

## Sample
- File element → `...GetFile?identifier=<guid>&contextId=<n>&openPreviewMode=True&noIndex=True` → opens in a tab
- Same URL with `openPreviewMode=False` → `attachment` → downloads

## Caveats
- **Switching editor types loses the existing description.** If you switch the Full description from one
  editor type to another (for example to the Content Template editor) and save, the content that was there
  before is not kept. Copy the description text first, switch, then paste it back in above the button
  before saving. Seen on several products, 2026-12-28.
- **The file is public.** `GetFile` returned the PDF to a client that wasn't logged in. Anyone with the
  link can download it, even on a closed storefront. That's fine for marketing pieces, but not for
  anything private.
- The download keeps the uploaded file's own name. Rename the file before uploading if customers shouldn't
  see an internal name such as a date-stamped one.
- If you replace the file in the element, the `identifier` GUID will probably change. Any hand-made link
  using the old GUID would then break. Not tested.
- The Content Templates admin tab (custom templates) may need Infigo support to turn on. The File element
  inside Builder (Platform) on a product description did not.

Source: [Content Templates](https://academy.infigo.net/academy/t/252/content-templates) (File, Button and Embed elements)
