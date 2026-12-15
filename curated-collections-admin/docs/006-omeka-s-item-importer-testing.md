# 006 — Testing the Omeka S Item Importer (site-to-site migration)

| | |
|---|---|
| **Status** | Open — placeholder, initial test done |
| **Installation(s)** | Omeka-S Workspace Demo 1 (Omeka S Item Importer installed) |
| **Type** | Module evaluation |
| **Raised by** | |
| **Date raised** | 2026-12-15 |
| **Modules involved** | Omeka S Item Importer; compared with CSV Import and direct API use |
| **GitHub Issues** | |

## Summary

Tested the Omeka S Item Importer for moving items from one Omeka S site to another. It's quite clean, but it doesn't map everything: numeric and controlled-vocabulary values come across as plain text. Overall, slightly better than CSV Import, but potentially not as efficient as working directly with the API from the terminal.

## Findings

**Before importing:** all vocabularies, ontologies and resource templates must already be on the target site.

**What works:** the import is quite clean.

**What doesn't map:**
- Numeric fields
- Controlled vocabularies

This happened even with the same version of the same module on both sites. These values don't come across with the correct data type, so they have to be imported as plain text.

## Options

| Option | Pros | Cons | Needs new module? |
|--------|------|------|-------------------|
| Omeka S Item Importer | Quite clean; slightly better than CSV Import | Vocabularies, ontologies and templates must be set up first; numeric and controlled-vocabulary values arrive as plain text | Yes (installed on demo) |
| CSV Import | Familiar | More manual mapping | Yes (installed on demo) |
| Direct API (scripts in the terminal) | Potentially most efficient; full control over data types | Needs scripting and API keys | No |

## Decision

_Not yet decided._

## Next steps

- [ ] Record which data types failed (module and data type names, e.g. Numeric Data Types, Custom Vocab)
- [ ] Try an API-based copy that keeps the original data types
- [ ] Write up a standard migration checklist (vocabularies → ontologies → templates → items)

## Log

- 2026-12-15 — Initial test. Placeholder created.
