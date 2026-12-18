---
title: "Further customisation of your storefront with Chameleon | ID:BG_024"
source: "infigo-academy"
url: "https://academy.infigo.net/p/297/further-customisation-of-your-storefront-with-chameleon-idbg_024"
type: "tutorial"
date: "unknown"
tags: [chameleon, css-override, editable-content, header-logo, homepage-banner, email-templates, category-url, storefront-look-and-feel]
relevance: "medium"
---

## Summary
Worked examples building on BG_023: per-Chameleon-group header logo, homepage banner imagery, banner button links, custom CSS files, and email message templates. All done in the storefront admin using Editable Content, CSS Override and Message Templates.

## Key takeaways
- Upload images/JSON/CSS to `Content Management > CSS Override` ("uploaded resources" section). Each uploaded file gets a copyable link to paste into Code Mirror editors. The upload area can itself be split per Chameleon group via `+`, or left in the default section.
- Recipe for logo / banner imagery: locate the Editable Content block (header is in Section one; `Homepage Banner`), click `+` to add a tab for each Chameleon group, copy the default tab's code into each, paste the group-specific CSS Override link over the image URL, `Save and Continue Edit`, then impersonate users to verify.
- Banner button link per group: category URL on the storefront is `<storefront token>/c/<categoryId>` (`c` = category, number = category ID). Find the ID in `Catalogue > Categories > Manage Categories > Edit` (the number at the end of the admin URL).
- Per-group custom CSS: `Content Management > CSS Override`, click `+`, choose the group, `Create`, open the new tab, upload a `.css` file, `Upload`. Admins can download the uploaded CSS. Demo changed button hover colour and featured-product accent colour.
- Email templates: `Message Templates` > Edit shows a `Default` tab (sent to people outside all groups); `+` > pick group > `Create` gives a per-group email body.
- Impersonate: `Customers > Customer Management > Impersonate`; use `Log Out` then `(back to customer list)` to switch users.

## Related
[[change-your-storefront-appearance-based-on-customer-using-chameleon]], [[setting-up-chameleon-and-managing-access]], [[about-chameleon]]
