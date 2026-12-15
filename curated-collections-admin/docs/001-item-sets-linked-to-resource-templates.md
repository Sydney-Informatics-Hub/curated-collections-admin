# 001 — Linking item sets to resource templates

| | |
|---|---|
| **Status** | Open — decision needed |
| **Installation(s)** | Sounding Solidarity (likely to recur on future projects) |
| **Type** | Limitation / Decision |
| **Raised by** | |
| **Date raised** | 2026-12-15 |
| **Modules involved** | Dynamic Item Sets, Advanced Resource Template (neither installed; modules can't be added) |
| **GitHub Issues** | |

## Summary

New items should go into the item set that matches their resource template automatically. Core Omeka S can't do this, and the two modules that can aren't available on this installation.

| Resource template | Item set |
|-------------------|----------|
| Person | People (225) |
| Event | Events (226) |
| Place | Place (227) |

## Context

Core Omeka S has no setting that links a resource template to an item set. Each item has to be added to its set by hand, which is easy to forget with several users adding content.

I added the existing items to their item sets manually. Without Dynamic Item Sets and/or Advanced Resource Template, there's no way to do this for future items inside Omeka.

## Findings

- **Dynamic Item Sets** — you save a search query on an item set (e.g. `resource_template_id[]=12`), and all matching items, existing and new, are attached to it automatically. This feature used to be part of Advanced Resource Template and was moved into this module. Caution: items added to the set by hand are removed if they don't match the query.
- **Advanced Resource Template** — lets you set an "is part of" link at the template level, so items show up as linked resources on the item set page. This is a linked-resource relationship, not item-set membership, and older versions that had automatic item-set attachment no longer do.
- **Core options:**
  - *Batch edit:* Advanced search by template → Edit all → Add to item sets. Reliable, but someone has to remember to rerun it.
  - *Per-user default item sets* (User settings): applies to every item the user creates, regardless of template, so it doesn't work when users add several types.
- **Database trigger** (MySQL `AFTER INSERT`) — Claude mentioned this as technically possible but **did not recommend it**: it bypasses Omeka, may not fire correctly because the template may be set after the row is created, and could break on upgrades.
- **External script via the REST API** — Claude's recommended no-module option. A script on a schedule (e.g. cron every 15 min) finds Person, Event and Place items not yet in their set and adds them, keeping any other item-set memberships. It only adds; it never removes. Untested on the live site so far. See [`scripts/omeka_assign_item_sets.py`](../scripts/omeka_assign_item_sets.py).
- **If the sets are only for public browsing:** a Browse preview block or navigation link with `resource_template_id[]=<ID>` always shows the current items, with no module or script.

## Options

| Option | Pros | Cons | Needs new module? |
|--------|------|------|-------------------|
| Dynamic Item Sets | Instant, fully automatic, managed in admin | Can't install here; detaches manually added items | Yes |
| Advanced Resource Template (is part of) | Shows items as linked resources on the set | Not real set membership | Yes |
| Scheduled API script | Automatic, no module, safe (add-only) | Needs a server/cron and an API key; runs on a delay | No |
| Batch edit | Core, no setup | Manual, easy to forget | No |
| Database trigger | Instant | Fragile, bypasses Omeka, upgrade risk — not recommended | No |
| Browse query instead of sets | Core, always current | Only solves public display | No |

## Decision

_Not yet decided._ We should agree on a standard approach for future projects, since this is likely to come up again. Suggested question: on new installs, do we include Dynamic Item Sets from the start, and for installs where we can't add modules, do we use the scheduled script?

## Next steps

- [ ] Decide on the standard approach for new projects
- [ ] For Sounding Solidarity: choose script vs. manual batch edit
- [ ] If script: create an API key, dry-run it, set up cron

## Log

- 2026-12-15 — Existing items added to People/Events/Place by hand. Issue created.
