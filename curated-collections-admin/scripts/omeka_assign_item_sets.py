#!/usr/bin/env python3
"""
Add Omeka S items to item sets based on their resource template.

  Person template -> People (225)
  Event template  -> Events (226)
  Place template  -> Place  (227)

Only ADDS items to sets; never removes anything. Existing item-set
memberships on each item are kept. Safe to run repeatedly (e.g. from cron).

Setup:
  1. In Omeka S admin: your user -> API keys -> create a key.
     Use an account that can edit all items (Editor/Supervisor/Admin),
     so private items and other users' items are included.
  2. Fill in BASE_URL below (or set the env vars).
  3. Check TEMPLATE_RULES labels match your template names exactly
     (Resource templates page). Matching ignores upper/lower case.
  4. Test:  python3 omeka_assign_item_sets.py --dry-run
     Then:  python3 omeka_assign_item_sets.py

Requires: pip install requests
"""
import os
import sys

import requests

BASE_URL = os.environ.get("OMEKA_API_URL", "https://YOUR-SITE.org/api")
KEY_IDENTITY = os.environ.get("OMEKA_KEY_IDENTITY", "PASTE_KEY_IDENTITY")
KEY_CREDENTIAL = os.environ.get("OMEKA_KEY_CREDENTIAL", "PASTE_KEY_CREDENTIAL")

# resource template label -> item set ID
TEMPLATE_RULES = {
    "Person": 225,
    "Event": 226,
    "Place": 227,
}

PER_PAGE = 100
AUTH = {"key_identity": KEY_IDENTITY, "key_credential": KEY_CREDENTIAL}
DRY_RUN = "--dry-run" in sys.argv


def get_all(endpoint, params=None):
    """Yield every resource from a paged API endpoint."""
    page = 1
    while True:
        r = requests.get(
            f"{BASE_URL}/{endpoint}",
            params={**AUTH, **(params or {}), "per_page": PER_PAGE, "page": page},
            timeout=60,
        )
        r.raise_for_status()
        batch = r.json()
        if not batch:
            return
        yield from batch
        page += 1


def template_ids_by_label():
    """Map lower-cased template label -> list of template IDs."""
    found = {}
    for t in get_all("resource_templates"):
        found.setdefault(t["o:label"].strip().lower(), []).append(t["o:id"])
    return found


def main():
    templates = template_ids_by_label()
    total_added = 0

    for label, set_id in TEMPLATE_RULES.items():
        ids = templates.get(label.lower())
        if not ids:
            print(f"!! No resource template named '{label}' - skipped. "
                  f"Available: {', '.join(sorted(templates))}")
            continue

        for template_id in ids:
            added = checked = 0
            for item in get_all("items", {"resource_template_id": template_id}):
                checked += 1
                current = [s["o:id"] for s in item.get("o:item_set") or []]
                if set_id in current:
                    continue
                if not DRY_RUN:
                    # PATCH replaces the item-set list, so send old + new.
                    r = requests.patch(
                        f"{BASE_URL}/items/{item['o:id']}",
                        params=AUTH,
                        json={"o:item_set": [{"o:id": i} for i in current + [set_id]]},
                        timeout=60,
                    )
                    r.raise_for_status()
                added += 1
                print(f"  {'[dry run] ' if DRY_RUN else ''}item {item['o:id']} -> set {set_id}")
            print(f"{label} (template {template_id}): checked {checked}, added {added} to set {set_id}")
            total_added += added

    print(f"Done. {total_added} item(s) {'would be ' if DRY_RUN else ''}added.")


if __name__ == "__main__":
    main()
