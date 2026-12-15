# 005 — Semantic search, autocomplete and smart search (placeholder)

| | |
|---|---|
| **Status** | Open — placeholder, early research |
| **Installation(s)** | General (any install); hosting constraint noted for Bluehost sites |
| **Type** | Module evaluation / Research |
| **Raised by** | |
| **Date raised** | 2026-12-15 |
| **Modules involved** | TypesenseSearch, Advanced Search |
| **GitHub Issues** | |

## Summary

A placeholder for improving search in Omeka S: semantic (meaning-based) search, autocomplete and smarter search generally. So far, nothing gives true semantic search out of the box. Advanced Search covers autocomplete and facets; TypesenseSearch is the closest starting point for semantic search but would need rewriting and a non-Bluehost server.

## Findings

### Semantic search — TypesenseSearch

- [Omeka S – TypesenseSearch](https://omeka.org/s/modules/TypesenseSearch/) is the closest thing found to a basis for a semantic search module.
- The Omeka module doesn't connect to Typesense's [vector search](https://typesense.org/docs/0.24.1/api/vector-search.html), so it would need to be rewritten to do this. (The linked docs are for Typesense 0.24.1; check the current version's docs.)
- Explored installing it: it needs either our own server (it can't run on Bluehost) or a cloud-hosted Typesense.
- It may not be a true vector semantic search as it stands.

### Autocomplete and smart search — Advanced Search

[Advanced Search](https://gitlab.com/Daniel-KM/Omeka-S-module-AdvancedSearch) improves the standard search, e.g.:
- visibility, thumbnails, "starts with" searching
- finding resources without templates
- searching several properties at once

It also adds search to the public interface, including:
- autocomplete
- filters and facets
- querying aggregated fields

### Further reading

- *Cultural Heritage Semantic Search* (SAGE journal article): https://journals.sagepub.com/doi/10.1177/22104968261502137 — more context and research to explore.

## Options

| Option | Pros | Cons | Needs new module? |
|--------|------|------|-------------------|
| Advanced Search | Autocomplete, facets, better public search; established module | Keyword search, not semantic | Yes |
| TypesenseSearch as is | Existing Omeka module | Needs own server or cloud Typesense; may not be true semantic search | Yes, plus Typesense server/cloud |
| TypesenseSearch rewritten for vector search | True semantic search possible | Development work; hosting off Bluehost | Yes (custom), plus Typesense |

## Decision

_Not yet decided._

## Next steps

- [ ] Read the *Cultural Heritage Semantic Search* article
- [ ] Check current Typesense vector search docs and cloud pricing
- [ ] Decide whether Advanced Search alone meets current needs
- [ ] Scope the work to add vector search to TypesenseSearch

## Log

- 2026-12-15 — Placeholder created with initial research.
