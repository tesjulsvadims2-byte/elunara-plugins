# How ChatGPT plugins work

Checked 2026-11-29. Sources: developers.openai.com/plugins (build/plugins, build/skills, concepts/skills, deploy/submission).

## What a plugin is
A ZIP with a manifest (`plugin.json`) and one or more parts:
- **Skills** — folders of Markdown instructions (`SKILL.md`) plus optional reference files and scripts. ChatGPT reads them and follows them in chat. No server needed.
- **MCP server** (optional) — a web service with tools the plugin can call. Needs hosting, test credentials, tool annotations, scans and stricter review.

## Our default: skills-only
Elunara plugins are skills-only unless a task truly needs live data.
- No server, no API keys, no user data reaches Elunara. Simpler privacy story.
- No MCP review requirements (no test credentials, no annotations, no domain verification, no rescans).
- Limit: the plugin can't check live prices, stock or orders, and can't track users. It can only link out.

## Package layout (skills-only)
```
plugin-root/
├── plugin.json                 # main manifest; listing in extensions.com.openai.interface
├── .codex-plugin/plugin.json   # Codex manifest; ignored if plugin.json has extensions.com.openai — keep in sync anyway
├── assets/                     # logo, composer icon (square, ≥48px, ≤4096px, ≤5 MiB)
└── skills/
    └── <skill-name>/
        ├── SKILL.md            # YAML frontmatter: name, description (≤1,024 chars)
        ├── references/         # method docs, meanings, examples
        ├── scripts/            # deterministic helpers (optional)
        └── assets/             # templates (optional)
```

## How users meet a plugin
- Plugins Directory listing: display name (≤30), subtitle (≤30), long description (≤4,000), logo, category, starter prompts (≤3).
- In chat: ChatGPT picks a skill when the user's request matches the skill `description`. The description is the main discovery lever inside chat — write it as "use when the user asks about X, Y, Z".
- Starter prompts appear as one-tap examples. Make them the three highest-intent questions.

## Who can publish
- A verified developer identity (Individual or Business) in the OpenAI Platform Dashboard. The verified name fills `developerName`.
- Organization owners, or members with Apps Management Write.
- Plugins created inside ChatGPT's Plugin Creator (chatgpt.com/plugins, USER scope, PRIVATE) are separate from the Platform submission flow until uploaded there. See `08-lessons-learned.md`.
