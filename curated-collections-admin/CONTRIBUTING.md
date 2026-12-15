# Adding and updating docs

## When you've tested or found something

1. Copy `docs/_template.md` to `docs/NNN-short-name.md`, using the next number (e.g. `004-csv-import-errors.md`).
2. Fill in the header table and the sections that apply. Delete the ones that don't.
3. Add screenshots to `assets/` named `NNN-description.png` (e.g. `004-error-message.png`), and link them from the doc:
   `![Error message](../assets/004-error-message.png)`
4. Add a row to the **Index** in `README.md`.
5. If there's follow-up work or a decision to make, open a **GitHub Issue** (New issue → *Admin follow-up*), link it to the doc, and add it to the doc's **Next steps**.

You can do all of this in the browser: on GitHub, use **Add file → Create new file**, or **Add file → Upload files** for screenshots.

## Updating

- Add dated entries to the **Log** at the bottom instead of rewriting earlier notes, so the history stays visible.
- When something is decided, fill in **Decision** (what, who, date) and set the status to Resolved in both the doc and the README index.
- When you close a GitHub Issue, copy the outcome into the doc first.

## Conventions

- **Dates:** YYYY-MM-DD.
- **Module names:** as listed on omeka.org/s/modules (e.g. *Dynamic Item Sets*, *Advanced Resource Template*).
- **Advice from outside sources** (forums, AI assistants, docs): say where it came from and whether we've tested it.
- **Don't commit** passwords, API keys, `LocalSettings.php` contents or personal email addresses. If the repo is public, check screenshots for emails and IP addresses, and be careful linking to admin pages or anything left open for editing.
