# Agent Skills

Personal reusable Agent Skills. Each new skill is a standalone folder containing `SKILL.md` and only the resources needed at runtime.

| Skill | Purpose |
|---|---|
| [fgui-art-integration](fgui-art-integration/SKILL.md) | PSD/resource import, FairyGUI component reuse, reskin, layout and verification |
| [feature-loop](feature-loop/SKILL.md) | Human-gated alignment, spec, tickets, implementation and review |
| [feishu-req-doc](feishu-req-doc/SKILL.md) | Authorized Feishu/Lark requirements snapshots with document structure and images |
| [project-rules](project-rules/SKILL.md) | Discover repository and domain rules without hard-coded project paths |
| [project-agent-setup](project-agent-setup/SKILL.md) | Maintain specialist agent definitions and supported host adapters |

Existing `*-cskill` folders and the `agent-skill-creator` submodule are retained.

## Usage

Copy or install the desired skill folder (including any `references/` resources) into the skill directory supported by your agent host, or your repository's project-local skills directory. Invoke by its name; feature-loop and project-agent-setup are intended for explicit user requests. Consult each host's own installation and discovery docs.

The reusable skills discover project layout, commands, conventions, and available integrations dynamically. FairyGUI and Feishu/Lark skills require those relevant tools, but do not assume a particular game, tenant, repository, operating system, or MCP tool. The original project-specific instructions stay in the project; do not publish user data, internal files, credentials, browser profiles, or cached requirements with a skill.
