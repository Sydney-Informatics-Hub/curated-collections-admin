# Curated Collections — Omeka S Admin Notes

A single place for everything we've tested, found and decided about our curated collections and Omeka S installations. It's mainly for admins. If someone asks "do we have documentation on X?", the answer should be a link to a file in this repo.

## How this repo works

There are two parts:

| | What it's for | Where |
|---|---|---|
| **Docs** (the record) | What we tested, what we found, screenshots, setup steps, the decision. Permanent, and the thing you send people. | [`docs/`](curated-collections-admin/docs/) — one Markdown file per topic |
| **GitHub Issues** (the to-do list) | Open questions, follow-ups and decisions still to make. Short-lived, and closed when done. | The repo's **Issues** tab |

Each GitHub Issue links to its doc, and each doc lists its open Issues under **Next steps**. When an Issue is closed, write the outcome into the doc's **Decision** or **Log** section, so the doc never relies on the Issue.

Why not use Issues alone? Findings end up scattered across comments, closed issues drop out of view, and an issue is awkward to hand over as documentation. Issues are good at tracking work, while files are better as a record.

## Index

| # | Topic | Installation | Type | Status |
|---|-------|--------------|------|--------|
| [001](curated-collections-admin/docs/001-item-sets-linked-to-resource-templates.md) | Linking item sets to resource templates | Sounding Solidarity | Limitation / decision | Decision needed |
| [002](curated-collections-admin/docs/002-contribute-module-evaluation.md) | Contribute module (public editing of records) | Demo site | Module evaluation | Open |
| [003](curated-collections-admin/docs/003-scripto-evaluation.md) | Scripto (transcription / text correction) | Demo site → TBC | Module evaluation | Open |
| [004](curated-collections-admin/docs/004-ocr-text-correction-options.md) | Options for OCR text correction by contributors | TBC | Module evaluation / decision | Recommendation made (Scripto) |
| [005](curated-collections-admin/docs/005-semantic-search-autocomplete.md) | Semantic search, autocomplete and smart search | General | Research (placeholder) | Open |
| [006](curated-collections-admin/docs/006-omeka-s-item-importer-testing.md) | Testing the Omeka S Item Importer | Demo site | Module evaluation (placeholder) | Open |
| [007](curated-collections-admin/docs/007-mapping-extensions-cluster-title-thumbnail.md) | Mapping Extensions: related item's title and thumbnail on map clusters (custom code) | Demo site | Limitation / fix | Resolved |

**Status values:** Open · In progress · Decision needed · Resolved · Won't fix

See also: [installations.md](curated-collections-admin/installations.md) (our sites and their modules) · [CONTRIBUTING.md](curated-collections-admin/CONTRIBUTING.md) (how to add a doc)

## Folders

```
README.md                          this file and the index
curated-collections-admin/
  CONTRIBUTING.md                  how to add or update a doc
  installations.md                 register of our Omeka S installations
  docs/                            one file per topic, plus _template.md
  assets/                          screenshots, prefixed with their doc number
  scripts/                         scripts and patches that docs refer to
.github/                           template for new GitHub Issues
```

## Finding things

- **By topic:** the index above.
- **By keyword:** search the repo with the search box at the top of GitHub. It searches every doc.
- **By module:** each doc lists its modules in the header table, so a search for the module name finds every doc that mentions it.
