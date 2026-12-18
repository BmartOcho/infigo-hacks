---
title: "Configuring text inputs | IV_007"
source: "infigo-academy"
url: "https://academy.infigo.net/p/330/configuring-text-inputs-iv_007"
type: "tutorial"
date: "unknown"
tags: [invent, text-variable, validation, regex, rich-text, prepopulation, form]
relevance: "high"
---

## Summary
Setting up a Text Variable that drives a text frame from a form field, including mode, pre-population, labels, help text and validation.

## Key takeaways
- `Variables` tab > `Add Variable` > `Text Variable`; enter a name.
- Text variable `Mode`: `Single Line` (single text box), `Multi Line` (text area), `Rich Text` (text area with font controls such as colour, font and size).
- Data pre-population: fills from the logged-in account (names, addresses, emails); choose `Nothing` to leave blank.
- Also: default value, UI label (text beside the box in the form), help text.
- Validation (Single Line and Multi Line only): preset email Regex available; minimum and maximum character count; the message shown to the end user is customisable for each check.
- Save, export MEX, import into the product, launch: typing in the form populates the linked text frame.
- Pair with frame restrictions: limit the customer's ability to select the text frame so data can only be entered via the form.

## Related
[[building-a-form-in-invent-for-use-in-megaedit]] [[number-variables]] [[date-and-time-variables]]
