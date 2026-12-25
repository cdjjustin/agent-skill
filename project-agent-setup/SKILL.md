---
name: project-agent-setup
description: Create or update maintainable project-specific specialist agents and their tool-facing adapters. Use when asked to add, edit, scaffold, or synchronize a project agent definition.
---

# Maintain project agent definitions

- Identify target repository, current agent host(s), existing adapter schemas, canonical source and any generator. Read the closest agent definition and the project instructions. Do not assume a particular folder, IDE, mandatory tool list, or generated format. Read current host documentation if the schema is uncertain.
- Clarify the agent's role, activation boundary, inputs, outputs, allowed operations, ownership and validation; infer what is safe from the repository context, ask when adding access or broadening authority would be consequential. Use least necessary tools and do not embed credentials, absolute machine paths, or private business examples in reusable prompts. Do not silently increase permissions, choose a different model, or bypass approvals.
- When canonical definitions exist, update the source rather than editing generated copies. Use the repository's prescribed name and metadata, add registry entries when required, then run its documented generator. Review the diff and run its check mode if available. Keep templates and unrelated agents intact.
- When no canonical system exists, create only the requested host-native agent definition using supported format. If multiple hosts are explicitly requested, choose a canonical portable description and small documented adapters, using supported schemas and preserving valid existing settings. Do not build a whole generation infrastructure for a single agent unless requested.
- Validate syntax, discoverability, correct role and tools, and any generated output. If authorized and useful, test with a small isolated realistic request without production writes. Do not claim a spawn or successful runtime evaluation from syntax alone. Report which hosts were updated and tested, and what remains unverified.
