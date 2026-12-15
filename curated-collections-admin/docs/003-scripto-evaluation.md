# 003 — Scripto evaluation (transcription / text correction)

| | |
|---|---|
| **Status** | Open |
| **Installation(s)** | Omeka-S Workspace Demo 1 (`omeka_demo1`); proposed for TBC |
| **Type** | Module evaluation |
| **Raised by** | |
| **Date raised** | 2026-12-15 |
| **Modules involved** | Scripto, plus a MediaWiki install (compared with Contribute, see [002](002-contribute-module-evaluation.md)) |
| **GitHub Issues** | |

## Summary

Installed Scripto on the demo site. It took a few hours to set up the wiki and link everything back to Omeka. The editing layout suits image-to-text correction (image beside the text), and we could make it work for TBC with some changes. There are gaps in pre-filled text, permissions, the public link and reviewing edits.

## Findings

### Public item page

A "Correct this text" link at the top goes to the editing page. Scripto doesn't create this link itself; it had to be added to the theme by hand (see setup step 11).
- Demo item: https://xiw.yhn.mybluehost.me/website_bff9c62a/omeka_demo1/s/friendship-in-fiction-across-the-atlantic/item/5946

![Public item page with "Correct this text" link](../assets/003-item-page-correct-this-text.png)

### Editing / review page

- The page image and the text sit side by side, with zoom, rotate and a layout toggle (side-by-side or stacked) and full-screen mode. This is the main advantage over Contribute.
- The text panel is blank by default. To pre-fill it with OCR text, the text has to be added to the wiki page (setup step 10).
- Each page has **Mark this revision as complete** and **Mark this revision as approved** checkboxes, plus **Revision history**.
- **Edit protection** is set per page; the default is "Allow all users", "Open to all; expiring never".
- Demo editing page: https://xiw.yhn.mybluehost.me/website_bff9c62a/omeka_demo1/scripto/1/5946/5948/edit

![Scripto page review: image beside text](../assets/003-scripto-page-review.png)

![Close-up of the review page and side panel](../assets/003-scripto-page-review-closeup.png)

### Project review and dashboard

- The project review lists items with date synced, last edited, page count and status (e.g. "In progress").
- Project settings: item set (*Articles*), media type `image/jpeg`, property `Scripto : content`, content type *Transcription*, visibility *Public*. **Actions** menu: Edit, Sync, Import content, Unimport content.
- The Scripto dashboard shows projects you own or review, your recent contributions (with diff/history links) and your watchlist.

![Scripto project review](../assets/003-scripto-project-review.png)

![Scripto dashboard](../assets/003-scripto-dashboard.png)

### Permissions

Editing permissions are set in `LocalSettings.php`, which is created when the wiki is set up. The default is that **everyone can edit**, so this has to be changed by hand. The demo is currently left open so others can see how it works.

### Tracking who edited

Edits feed back into the Omeka Scripto review panel, but it doesn't make clear which user made which edit, and some changes can't be accepted or rejected. There's no track-changes view.

However, the review page shows the latest revision by an IP address (blurred in the screenshot) rather than a username. MediaWiki records the username for logged-in edits and the IP for anonymous ones, so **requiring login may solve the tracking problem**, and **Revision history** may already show it per edit. To be checked.

## Setup steps (as done on the demo site)

1. Download Scripto and add it to the Omeka server. Don't install it yet; it won't run without the wiki.
2. Download and install MediaWiki on the same server: https://www.mediawiki.org/wiki/Download
3. Create a database for the wiki (separate from Omeka, same server).
4. Work through the MediaWiki setup in the browser (`mw-config`).
5. Upload `LocalSettings.php` to the wiki folder. **Editing permissions are set in this file; the default is that anyone can edit.**
6. Connect the wiki API to Omeka on Scripto's config page.
7. Log into Scripto in Omeka (Scripto menu under Modules) with the wiki username and password.
8. Add a project and point it at the item set containing the documents to edit. It has to be an existing item set with editable documents.
9. Set the project's editing property to `scripto:content`. This is blank by default (see step 10).
10. To pre-fill the editing screen, add the text in the wiki: the item's wiki page is empty by default and has to be created. There may be a way to automate this (the project's **Import content** action is worth checking).
    - Demo wiki: https://xiw.yhn.mybluehost.me/website_bff9c62a/wiki/index.php/Main_Page
11. For a "Correct this text" link at the top of the item page, add a `show.phtml` file to the theme folder on the server. This has to be redone if the theme is changed.
12. Note: the Omeka Scripto review panel doesn't allow some changes to be accepted/rejected, and has no track-changes option.

## Issues to resolve before using on TBC

| Problem | Possible fix | Effort |
|---------|--------------|--------|
| Text panel blank by default | Check **Import content**; otherwise script wiki page creation from OCR text (MediaWiki API) | Low to medium |
| Default permissions: anyone can edit | Restrict in `LocalSettings.php` (logged-in users only) and per-page edit protection | Low |
| "Correct this text" link needs a theme override | Keep `show.phtml` in this repo and reapply on theme changes | Low |
| Unclear who made which edit | Require login; check Revision history | Low to check |
| Some changes can't be accepted/rejected; no track changes | Investigate; may need to review in the wiki | Unknown |

## Options

| Option | Pros | Cons | Needs new module? |
|--------|------|------|-------------------|
| Scripto as is | Purpose-built; image beside text | Several hours of setup per site; gaps above | Yes (Scripto + MediaWiki) |
| Scripto with fixes above | Could work for TBC | Development and maintenance on two systems | Yes |
| Contribute (002) | Much simpler; edits tied to users | Form needs modifying for image-to-text; defacement risk | Yes (Contribute) |

## Decision

_Not yet decided._

## Next steps

- [ ] **Close open editing on the demo wiki** once people have seen it. An open MediaWiki is quickly found by spam bots.
- [ ] Check whether Revision history shows the user per edit, and test with login required
- [ ] Test **Import content** for pre-filling text from OCR
- [ ] Add the `show.phtml` override to this repo
- [ ] Compare with Contribute (002) and decide for TBC

## Log

- 2026-12-15 — Installed and tested on demo site. Doc created with screenshots.
