# 004 — Options for OCR text correction by contributors

| | |
|---|---|
| **Status** | Open — recommendation made |
| **Installation(s)** | TBC (applies to any install needing OCR correction) |
| **Type** | Module evaluation / Decision |
| **Raised by** | |
| **Date raised** | 2026-12-15 |
| **Modules involved** | Contribute, Collecting, Comment, Scripto; From the Page (external platform) |
| **GitHub Issues** | |

## Summary

We looked at the ways contributors could correct OCR text in an Omeka S install, for TBC. The modules we first had in mind, Contribute and Collecting, won't work for this. **Our best option for OCR editing is Scripto.** From the Page would be better, but it's much more complicated to set up.

## Context

TBC needs contributors to correct OCR text against the page image. We compared the Omeka S modules that let the public add or change content, plus one external platform.

## Findings

| Module or platform | Source | Functions | Suitable for OCR correction? |
|--------------------|--------|-----------|------------------------------|
| [Contribute](https://omeka.org/s/modules/Contribute/) | Omeka S module | Metadata additions only, to specified fields in specified templates. User authentication settings can be adjusted. | No — field editing only; see [002](002-contribute-module-evaluation.md) |
| [Collecting](https://omeka.org/s/modules/Collecting/) | Omeka S module | Gathers submissions, including media, through a form. | No — for new submissions, not editing existing text |
| [Comment](https://omeka.org/s/modules/Comment/) | Omeka S module | Similar to blog comments on a post. | No |
| [Scripto](https://omeka.org/s/modules/Scripto/) | Omeka S module | Omeka's own transcription module. Displays an editing box next to the image, allows admin review, stores plain text. Requires a MediaWiki installation on the same server. | **Yes — best option**; see [003](003-scripto-evaluation.md) |
| [From the Page](https://github.com/benwbrum/fromthepage) (with IIIF) | Standalone platform, integrated through IIIF | Top-of-the-line OCR editing platform. [Hosted/paid version](https://fromthepage.com/), or deploy the [open-source version from GitHub](https://github.com/benwbrum/fromthepage) and connect to Omeka with IIIF. | Yes — best features, but much more complex to set up |

## Options

| Option | Pros | Cons | Needs new module? |
|--------|------|------|-------------------|
| Scripto | Runs inside Omeka; image beside text; admin review | MediaWiki install on the same server; setup gaps listed in 003 | Yes (Scripto + MediaWiki) |
| From the Page — hosted | Best editing platform; no server work | Paid; content lives outside our install | No (IIIF connection) |
| From the Page — self-hosted | Best editing platform; open source | Separate platform to deploy and maintain; IIIF set-up | No (separate platform + IIIF) |
| Contribute / Collecting / Comment | Simple to install | Don't support editing OCR text against an image | Yes |

## Decision

_Recommendation:_ Scripto for TBC. Not yet confirmed.

## Next steps

- [ ] Confirm Scripto for TBC
- [ ] Work through the fixes listed in [003](003-scripto-evaluation.md)
- [ ] If more capacity is needed later, revisit From the Page (hosted cost vs. self-hosting effort)

## Log

- 2026-12-15 — Options compared. Doc created.
