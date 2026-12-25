---
name: project-rules
description: Discover and apply repository-specific project instructions and domain rules when starting work in an unfamiliar codebase or when navigating tasks across multiple subsystems. Use when rule discovery is needed, not as a replacement for existing agent instruction hierarchy.
---

# Project rule discovery

1. Establish the actual repository/workspace root and requested target files. Read applicable repository instructions (e.g. AGENTS.md, CLAUDE.md, project rules, tool-specific rule manifests) and nested directory rules along the target path. Honor the current runtime's instruction hierarchy, explicit user constraints and authorization. If already loaded, avoid repeating large rule files.
2. Find any documented rule index, generated adapters, source-of-truth directory and synchronization/check command. Apply global rules; load only domain-specific rules covering current files or requirements. Do not assume a fixed project structure or read unrelated secrets/private documents. If an instruction conflicts with a higher-priority boundary or the user request, resolve it before changing code.
3. Inspect actual definitions, generated artifacts, existing patterns and source requirements before writing. Where the project uses code generation (bindings, schemas, localization, data tables, metadata), identify the generator and canonical source; do not hand-edit outputs unless the repository explicitly allows it. Use existing code navigation/index tools when present; fallback to ordinary search/read when unavailable.
4. Preserve unrelated working-tree changes. Determine the repository's shell, encoding, build and test conventions; explicitly preserve UTF-8 where applicable and validate textual output. Do not assume Bash syntax on Windows or a particular runtime/package manager. Choose tests appropriate to the change, and verify actual behavior when requested.
5. When changing rule or agent source files, run their documented generator/check steps only if present and authorized. Verify differences across adapters and preserve unrelated settings; do not create a sync script or impose global rules without a separate request.
6. Summarize applicable rules, actual checks and blockers in the user's preferred language. Generic guidance never supersedes project-specific behavior, required approvals, or current user instructions.
