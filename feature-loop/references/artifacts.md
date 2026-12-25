# Minimal portable feature-loop artifacts

Use existing repository templates when available. Otherwise use these formats in the selected work directory. File paths are relative to the repository root unless noted.

## loop-state.md

```yaml
slug: feature-name
phase: align # align | spec | tickets | implement | review-final | done
current-ticket: null
pipeline-step: none # claim | architect | extract | worker | verify | healer | review | review-fix | review-pass | none
awaiting: user-input
healer-round: 0
review-round: 0
```

Also record confirmed decisions and last successful checks in a concise log. Update after each gate and transition; preserve history.

## spec.md

```markdown
# Feature title
## Goal and user context
## Scope and non-goals
## Requirements and behavior
## Source requirements
<!-- Exact source, local snapshot/version, captured time; or none -->
## Approved deviations
<!-- Requirement reference, decision/reason, approver/date; or none -->
## Acceptance scenarios
## Dependencies and risks
## Open questions
## Revisions
```

## issues/NN-slug.md

```markdown
# NN: Title
Status: open
Type: task
Blocked by: none
## Goal and context
## Requirement references
## Files and ownership
## Acceptance
- [ ] Observable behavior
## Verification
## Verify log
## Review log
```

Use open → claimed → in-progress → done. Verification pass keeps in-progress until the review gate is resolved. Do not recycle IDs.

## issues/NN-slug.task.json

```json
{
  "id": "01",
  "type": "task",
  "blocked_by": [],
  "files_allowlist": ["relative/path"],
  "owns": ["relative/path"],
  "symbols": [],
  "requires": [],
  "forbidden": [],
  "context_refs": [],
  "requirement_refs": [],
  "acceptance": [],
  "effects": [],
  "verify": {
    "commands_or_manual_checks": [],
    "max_healer_rounds": 3,
    "max_review_rounds": 3
  }
}
```

Replace illustrative placeholders with exact paths and acceptance before execution. Ownership must be non-overlapping across concurrent writers. Treat any necessary scope expansion as a deliberate manifest update, not an implicit permission.

## review-final.md

```markdown
# Final review
## Standards
## Spec and acceptance
## Source requirement alignment and omissions
## Verification evidence
## Findings, resolutions, and explicitly waived items
## Remaining limitations
```

Each finding records location, evidence, impact, decision, and verification. If source documents are absent, record why that axis was skipped. Preserve prior review rounds.
