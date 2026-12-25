---
name: feishu-req-doc
description: Read and preserve authorized Feishu/Lark wiki or document requirements as structured Markdown, with table and image placement, source metadata, and a local index. Use for requirement/design document capture and refresh.
---

# Feishu/Lark requirement document capture

## Access

- Use the user's authorized connected Feishu/Lark API or document connector if it exposes the complete document and attachments. Otherwise use the existing authenticated browser session through a supported browser tool; locate the exact user-provided URL or open a new tab in that session. Do not redirect or reload unrelated tabs. Recognize `*.feishu.cn/wiki/<token>` and `*.larksuite.com/wiki/<token>` plus supported doc links; never mistake a login redirect containing the token for the actual document.
- If authorization or a tool is missing, report the precise blocker and ask for an authorized sign-in/connection. Do not copy browser profiles, extract/decrypt cookies, capture credentials, restart the user's browser, or use hidden/authentication-bypassing APIs. Do not share private snapshots or include them in Git by default.
- For an ordinary summary, read the relevant sections only. For a requested complete snapshot, include all accessible document blocks. Ask only when title/source selection is ambiguous.

## Extract and validate

1. Use the connector's structured content and pagination when available. With the browser, read the current visible document state, identify the actual scroll container, and gather virtualized blocks in bounded increments to the end. Merge overlaps with stable block identity where available, preserving original order. Do not rely on one viewport, a single body text dump, or deduplicate distinct repeated list/table content.
2. Preserve actual outline heading levels, paragraph order, lists, meaningful formatting, tables and links. Numbered principles and table cell IDs are not headings. Preserve all table rows/columns in their original order; place each image in its source cell or block, not a guessed nearby section. For merged or complex cells use Markdown-compatible HTML or document the span; preserve meaning.
3. Retrieve only image assets referenced by the authorized document through the connected capability. Store images beside the snapshot using relative paths, stable names and correct file types. If bytes cannot be saved, retain an accessible source reference/description and report exactly what is missing. Never invent graphics or text. Preserve private URL/file access constraints.
4. Cross-check source outline, section count, representative tables/images, last section, and accessibility of relative links. An unreadable page is not an empty requirements document.

## Save and use

Use the destination specified by the user or project. If the repository uses requirement snapshots, default to `.scratch/req-docs/<safe-title>.md` and `assets/<safe-document-id>/`; otherwise choose a local project notes folder and preserve existing naming. Avoid unsafe filename characters and collisions.

Include the title, source URL or safe identifier (do not persist authorization secrets), retrieval date/time and timezone, purpose, document version if visible, and capture limitations. Maintain `INDEX.md` with title, source, local path, timestamp and optional deviation record; preserve unrelated entries. On refresh, compare prior snapshots and record changed requirements and potentially superseded approved deviations, without unilaterally changing implementation or accepted decisions. Do not overwrite user-authored notes.

Provide the full Markdown and index update when requested; summarize purpose, key rules, data/configuration, UI or API entrypoints where relevant, acceptance scenarios and missing information. Make extraction fidelity and implementation status separate. Do not commit, post, or sync private content to a third-party destination without explicit authorization.
