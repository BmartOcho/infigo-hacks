---
title: Header dropdown that follows categories automatically
tags: [header, navigation, categories, content-template, show-on-home-page]
---

**Problem:** A header "Categories" dropdown built by hand (Header Dropdown Item, or raw `<a class="navbar-item" href="/c/ID/slug">` links in the header HTML) doesn't change when categories are added or deleted. New categories are missing from it, and links to deleted categories stay and go to dead pages. Seen on a client storefront on 2026-12-17: Insurance Coverage Materials (ID 140) and a new Admin category were missing.

**Root cause:** The header Content Template lists only the links typed into it. Hand-built dropdown items don't read the category list.

**Fix:** Editable Content → Header → **Add Content → "Header Item - Automatic Categories"**, then delete the hand-built Categories dropdown. The automatic item lists every category with **Show on Home Page** ticked. Ticking or unticking that box, or deleting the category, updates the menu. Save, then clear the Infigo cache.

**Caveats:**
- Show on Home Page also drives the homepage Featured Categories grid (`.homePageCategories`). The header and the homepage grid can't hold different category lists with this setting.
- Not yet verified on a live site: the order of the list (probably each category's Display Order); whether categories hidden by Access Permissions drop out of it; and how it handles subcategories.
- Academy article p/2030 was "currently unavailable" on 2026-12-17. The details above come from the search snippet plus the header guide.

**Sources:** [Automatically Populating Your Storefront Header with Featured Categories](https://academy.infigo.net/p/2030/automatically-populating-your-storefront-header-with-featured-categories) · [Designing your website header](https://academy.infigo.net/academy/p/277/designing-your-website-header-bg_003b)

## Related: header icons missing (Search / Admin / Basket)

**Problem:** On the header, the Search and Admin buttons show up empty, and the Basket has no icon. Seen on a client storefront on 2026-12-17.

**Root cause:** The header content editor strips empty `<i class="fas …"></i>` icon tags when the template is saved. All that's left are empty anchors such as `<a class="button … navbar-search-toggle"> </a>` and empty `<div class="icon is-relative">&nbsp;</div>` wrappers. Adding the tags back to the HTML doesn't last: the next save strips them again.

**Fix:** Draw the icons in the CSS Override so the editor never sees them. Use a `::before` with `background-color: currentColor` and `mask: url("data:image/svg+xml,…")` on `#main-nav .navbar-search-toggle`, `.admin-link` and `.basket-link`. The icon takes the button's text colour, and it doesn't depend on Font Awesome. Live and verified 2026-12-17.

**Caveat:** If a theme update brings the `<i>` icons back, each button would show two icons. In that case, remove the CSS block.
