# OffMedian MCP Server & X Intelligence Skill

> Official read-only Streamable HTTP MCP server (`io.github.offmedian/offmedian-mcp`) and installable `offmedian-x-intelligence` Agent Skill for **Claude Code, Claude Desktop, Cursor, Codex, Antigravity, Windsurf, and Cline**.

Connect your coding and research agents to live bilingual (EN + ZH) X intelligence from **[OffMedian](https://offmedian.com)**: 24h/7d/30d outlier posts ranked against progressive 30d/60d/90d creator reach baselines, cross-language EN-to-ZH signal lag clusters across 6 domains and 24 sub-sectors, 9-dimensional creator profiles with Personalized PageRank authority, daily UTC signal digests, AI/developer perks, and X-sourced opportunities.

- **Website**: <https://offmedian.com> ([中文](https://offmedian.com/zh))
- **Hosted MCP endpoint**: `https://offmedian.com/mcp` (`POST` Streamable HTTP JSON-RPC 2.0; `GET` returns public capabilities metadata)
- **API & MCP Setup Hub (Personal Keys)**: <https://offmedian.com/agent>
- **Server Card**: <https://offmedian.com/.well-known/mcp/server-card.json>
- **Hosted SKILL.md**: <https://offmedian.com/skill.md>
- **Auth Spec**: <https://offmedian.com/auth.md>
- **llms.txt**: <https://offmedian.com/llms.txt>
- **OpenAPI 3.1**: <https://offmedian.com/openapi.json>
- **Methodology & Null-Honesty**: <https://offmedian.com/methodology>
- **Operator & Legal**: [About](https://offmedian.com/about) · [Pricing](https://offmedian.com/pricing) · [Terms](https://offmedian.com/terms) · [Privacy](https://offmedian.com/privacy)

---

## Authentication (Personal Bearer API Key)

1. Sign in at <https://offmedian.com/agent> (Google OAuth or 6-digit email verification code).
2. Create a personal API key (`om_live_<48_hex_chars>`). Keys are stored server-side as SHA-256 digests and can be revoked anytime at `/agent`.
3. Pass `Authorization: Bearer om_live_...` on `POST https://offmedian.com/mcp` (and `GET https://offmedian.com/api/v1/*`).

Free accounts include 1 active key (`30 req/day`, `400 req/month`, `24h`/`7d` windows, compact payloads); Pro accounts unlock 5 keys (`1,000 req/day`, `20,000 req/month`, `30d` window, full payloads, and cursor pagination). Non-billable MCP control methods (`initialize`, `ping`, `tools/list`, `resources/list`, static `offmedian://domains` and `offmedian://methodology`, and `resolve_date_range`) do not deduct quotas. See <https://offmedian.com/auth.md> for full rate-limit details.

---

## Quick Start

### Claude Code

```bash
claude mcp add --transport http offmedian https://offmedian.com/mcp \
  --header "Authorization: Bearer om_live_YOUR_PERSONAL_KEY"
```

See [`configs/claude-code.md`](configs/claude-code.md) for `.mcp.json` project configuration.

### Cursor

Add to `.cursor/mcp.json` in your repository or `~/.cursor/mcp.json` globally (template: [`configs/cursor.json`](configs/cursor.json)):

```json
{
  "mcpServers": {
    "offmedian": {
      "url": "https://offmedian.com/mcp",
      "headers": {
        "Authorization": "Bearer om_live_YOUR_PERSONAL_KEY"
      }
    }
  }
}
```

### Claude Desktop

Add to `claude_desktop_config.json` (template: [`configs/claude-desktop.json`](configs/claude-desktop.json)):

```json
{
  "mcpServers": {
    "offmedian": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://offmedian.com/mcp",
        "--header",
        "Authorization: Bearer ${OFFMEDIAN_API_KEY}"
      ],
      "env": {
        "OFFMEDIAN_API_KEY": "om_live_YOUR_PERSONAL_KEY"
      }
    }
  }
}
```

### Install the `offmedian-x-intelligence` Skill

```bash
npx skills add offmedian/offmedian-mcp --skill offmedian-x-intelligence
```

Or copy [`skills/offmedian-x-intelligence/SKILL.md`](skills/offmedian-x-intelligence/SKILL.md) (synced with <https://offmedian.com/skill.md>).

---

## Included MCP Tools (10 Read-Only Tools)

All tools carry `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, and `openWorldHint: false`. Default `verbosity` is `"compact"` (Markdown + `structuredContent` with `observedAt`, `evidenceId`, `sourceUrls`, `limitations`, `gaps`). Untrusted external X text, quotes, and bios are fenced between `[UNTRUSTED_EXTERNAL_X_CONTENT_START]` and `[UNTRUSTED_EXTERNAL_X_CONTENT_END]`.

- `get_hot_posts`: Filter 24h/7d/30d breakout X posts and full threads by domain, sub-sector, source language (`all|en|zh|ja|ko`), playbook archetype, or sort (`hot|outlier|bookmarkRate|latest`).
- `get_rising_topics`: Fetch clustered rising topics, domain/sub-sector mindshare, and EN-to-ZH `signalLag` windows (`signedLagHours`, `en_leading`, `leadEnPost`).
- `get_creator_profile`: Inspect progressive 30d/60d/90d reach baselines, reach efficiency, Personalized PageRank authority score, EarlyLore shipped products, and top hits for an X `@handle`.
- `get_daily_digest`: Read a UTC Daily Signal Digest issue's TL;DR, key storylines, breakout spotlight, tool radar, and EN-to-ZH signal lag table.
- `search_creators`: Query the tracked creator directory by domain, language, tier (`rising|core|flagship|mega`), lens, efficiency, or 7-day follower growth.
- `match_creators`: Match a collaboration brief or product description to indexed X creators and inspect match rationales.
- `list_perks`: Find active AI model credits, dev tools, cloud grants, creator tools, and hackathons tracked from X.
- `list_opportunities`: Track hiring roles, early-access product launches, and grants/funding sourced from X posts.
- `list_ai_works`: Find AI-generated games, images, and videos shared on X. Set `prompt` to `true` to require original prompt text or `playable` to `true` to find interactive demos.
- `resolve_date_range`: Convert date presets (`today`, `yesterday`, `7d`, `30d`, `this_week`) into canonical UTC `YYYY-MM-DD` date ranges.

## Included MCP Resources (3 Resources)

- `offmedian://domains` (`application/json`): Canonical 6 domains (`ai`, `tech`, `indie`, `growth`, `finance`, `web3`) and 24 sub-sectors.
- `offmedian://methodology` (`text/markdown`): Progressive 30d/60d/90d baseline, `0.25x` reciprocal-damped PageRank, EN-to-ZH signal lag, and strict null-preservation rules.
- `offmedian://freshness` (`application/json`): Live tracked creator count and latest observation timestamp.

---

## License

[MIT](LICENSE)
