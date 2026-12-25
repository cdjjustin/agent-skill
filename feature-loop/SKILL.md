---
name: feature-loop
description: Run or resume a human-gated feature delivery loop from requirement alignment through specification, tickets, implementation, verification, and review. Use on explicit feature-loop requests or when resuming a feature slug; does not implicitly commit or publish changes.
---

# Feature loop

Align → Spec → Tickets → Implement → Review → Done. Keep durable state and preserve completed work. This skill is framework- and agent-independent: use repository instructions and existing tools if available; the bundled [artifact templates](references/artifacts.md) are self-contained fallbacks.

## Boot and resume

Discover the project root, applicable rules, available test/review tools and issue-tracker convention. Use the project's configured work area; if none, use `.scratch/<feature-slug>/` for spec, tickets, task manifests, review reports and loop-state. Keep sensitive requirement snapshots local and out of commits unless explicitly authorized.

- Resolve a stable kebab-case slug; if ambiguous ask. Same slug means same folder. Before writing, read loop-state and enumerate tickets. If the state is incomplete, resume the exact phase/current ticket/sub-step/awaiting gate. If state is missing, reconstruct from evidence without changing completed tickets.
- New work creates state and enters Align. If complete, ask whether to extend (recommended), reopen spec, reopen open tickets, choose a new slug, or archive and restart. Completed tickets remain immutable history. Reopening does not authorize deletion or renumbering. Archive only on explicit approval; verify paths.
- Append new tickets with the next unused numeric prefix. Update the spec additively with revision notes and record approved deviations with source and date. Preserve original files.
- Persist state after meaningful transitions. If a gate is unanswered, stop or resume at that gate on the next explicit continuation; never infer approval. If the user explicitly authorizes continuous implementation with specified gates, honor that scope.

## Align and plan

1. Align by exploring code and existing requirements before asking; ask one focused question at a time with a recommended answer, especially when behavior, scope or acceptance is ambiguous. If an interview skill is available, use it; otherwise this process is sufficient.
2. Draft `spec.md` from actual requirements: goals, scope, non-goals, user-facing behavior, dependencies, acceptance, source references, approved deviations and open questions. Record exact source versions/timestamps for documents. If none, say so. Confirm the spec.
3. Break it into small independently verifiable tickets with IDs, dependencies, planned files, precise acceptance and verification. Ask for confirmation before publishing the breakdown and starting implementation unless already authorized. Use the project's issue system if explicitly requested; otherwise write local tickets. Add new tickets rather than replace historical ones.

## Implement the frontier

Choose an open ticket whose dependencies are complete, preferably the smallest or next numeric ID. If no frontier exists but incomplete tickets remain, identify the dependency cycle or blocker, not Done.

- Claim the ticket and set phase/sub-step. For complicated algorithms, first design contracts, invariants and optionally create isolated testable stubs; skip stub creation for obvious edits, wiring and configuration.
- Extract a task manifest: explicit allowed files, owned files, symbols, requirements, forbidden effects, source references, holes, acceptance, verification. Read related code and rules needed for correctness, not unrelated documents. If dependencies or file boundaries change, revise the manifest with justification and approval when scope expands. No parallel writes to the same files.
- Self-execute by default. Delegate only when available and authorized, separate ownership by files, provide the manifest and necessary context; use project-native specialist agents if available. Do not require an invented agent name, an external service, or a particular model. Respect the user's chosen model and platform.
- Verify targeted behavior with repository-native checks, including required generators, compilation, lint, tests, and actual UI interactions when appropriate. Do not edit generated files manually or run concurrent conflicting global builds/generation. Record each actual result and what was not tested. On failure fix only the failing scope and repeat the relevant checks (max three self-healing rounds by default, then report the blocker). Verification alone is not review completion.

## Review and human gates

- Review each ticket against **implementation standards**, **confirmed spec and acceptance**, and when source requirements exist, **alignment with referenced requirement sections**. Collect tracked changes plus all scoped untracked new files (e.g. `git diff HEAD -- <paths>` and `git ls-files --others --exclude-standard -- <paths>` in Git). Other VCS use their equivalent; do not assume clean state or omit new files. Read full new files. Distinguish pre-existing changes, test fixtures, and your own work.
- Use independent review axes if available, authorized and proportionate; otherwise review each axis yourself and label the evidence. A trivial change can combine axes. Review using actual project rules, current spec and immutable source snapshots; approved deviations are explicit. Do not refresh requirements or silently reinterpret them mid-review.
- Fix standards/spec findings locally inside the authorized allowlist; re-review dirty axes only, carrying forward unaffected results. If control flow, public contract, data protocol or substantive behavior changes, also recheck affected spec and requirement axes. Limit automatic review-fix rounds (default three). Escalate remaining issues to user with exact findings; a waiver must be explicit.
- Requirement disagreements or omissions require triage, not automatic scope expansion: fix within scope after agreement, append a follow-up ticket, record an accepted deviation, or explicitly waive with reason. Do not mark a ticket done while untriaged findings remain. Fill missing requirement refs from evidence and ask if uncertain.
- Record review/verification evidence. Mark ticket Done only after acceptance and clean/approved review. At a per-ticket human gate summarize files, acceptance, checks, findings/waivers and risks; continue to the next ticket only when authorized under the current gate policy.

## Final review

When all tickets are done, review the union of their manifests against project standards, the full spec, and full referenced requirements (including omitted requirements). Handle fixes/triage as above. Reopen the loop if follow-up tickets are approved. For localized projects, inventory unresolved localization placeholders and actionable missing strings as a separate report if applicable; do not force localization onto nonlocalized software. Record final evidence and mark workflow Done only when there are no unresolved gates or tickets. Give spec/ticket/review paths, acceptance and actual checks, unresolved limitations, and explicitly note uncommitted status unless the user authorized a commit. Same slug remains available for extensions.

Do not manage Git/SVN branches, commits, publication or external issue mutations unless separately authorized. Use the user's preferred output language; keep technical identifiers unchanged.
