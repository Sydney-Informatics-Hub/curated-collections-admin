# 002 — Contribute module evaluation (public editing of records)

| | |
|---|---|
| **Status** | Open |
| **Installation(s)** | Omeka-S Workspace Demo 1 (site: *Friendship in Fiction Across the Atlantic*) |
| **Type** | Module evaluation |
| **Raised by** | |
| **Date raised** | 2026-12-15 |
| **Modules involved** | Contribute (compared with Scripto, see [003](003-scripto-evaluation.md)) |
| **GitHub Issues** | |

## Summary

Tried the Contribute module as an alternative to Scripto for letting users correct text from images. It's much easier to install, but the public editing form isn't usable for image-to-text correction without modifications.

## Context

We want users to correct or transcribe text shown alongside a page image (JPG plus OCR/copied text).

## Findings

### Public side

Contribute adds an **"Edit this record"** link at the end of every record. Only records and fields where contributing is enabled can be edited.

![Public item page with "Edit this record" link](../assets/002-contribute-public-edit-link.png)

The link opens the editing form. Problems for image-to-text correction:
- The image of the text is only a link in the form, so the user has to click it to see it.
- The image doesn't sit next to the editing box.
- The editing box is too small (this may be easy to change).
- Only fields set as editable show an editing box. The text to correct has to be added to a field on the item first, and that field set to allow contributor editing.

![Contribute editing form, annotated](../assets/002-contribute-edit-form.png)

> Note: the caption on this screenshot says it opens from "Correct this text", which is the Scripto link (see 003). Check which link it came from.

### Admin side

- Contributions are listed under **Modules → Contributions**, with the contributor's username and the date. Icons on each row let an admin review, approve/reject, email the contributor, edit or delete.
- Each item also has a **Contributions** tab showing who contributed (by email), when, and its status, with accept/reject buttons.
- Changes save when the user clicks Submit, and an admin can reverse them.
- Contributor tracking: each contribution is tied to a user, which Scripto doesn't show clearly (see 003).
- Easier than Scripto to set which users can edit.

![Contributions list in admin](../assets/002-contribute-admin-list.png)

![Contributions tab on an item](../assets/002-contribute-item-contributions-tab.png)

### Risk

If editing is open to anyone, a defaced record displays publicly until the original is restored.

## Options

| Option | Pros | Cons | Needs new module? |
|--------|------|------|-------------------|
| Contribute, default display | Quick to set up; edits tied to users | Form unusable for image-to-text editing | Yes (Contribute) |
| Contribute + theme/template changes | Keeps easy permissions, user tracking and admin revert | Development work; may need redoing on theme updates | Yes (Contribute) |
| Contribute, logged-in users only | Removes most of the defacement risk | Smaller pool of contributors | Yes (Contribute) |
| Scripto instead | Built for transcription; image beside text | Heavy setup (see 003) | Yes (Scripto + MediaWiki) |

## Decision

_Not yet decided._

## Next steps

- [ ] Find out how much theme work it would take to show the image beside a larger editing box
- [ ] Check whether contributions can be held for approval before they show publicly, rather than reverted afterwards
- [ ] Confirm which link opens the form in `002-contribute-edit-form.png`
- [ ] Compare with Scripto (003) and pick one for TBC

## Log

- 2026-12-15 — Tested on demo site. Doc created with screenshots.
