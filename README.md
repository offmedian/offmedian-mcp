# OffMedian MCP Server & X Intelligence Skills

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-offmedian-offmedian-mcp-7ea78ff2/badge.svg)](https://www.tensorblock.co/mcp/servers/github-offmedian-offmedian-mcp-7ea78ff2)

> Official read-only Streamable HTTP MCP server (`io.github.offmedian/offmedian-mcp`) and installable Agent Skills (`offmedian-x-intelligence`, `x-outlier-signal-radar`, `x-creator-reach-audit`) for **Grok Bot, Meta Muse, Claude Code, Claude Desktop, Cursor, Codex, Antigravity, Windsurf, and Cline**.

Connect your coding, social, and research agents to live bilingual (EN + ZH) X intelligence from **[OffMedian](https://offmedian.com)**: 24h/7d/30d outlier posts ranked against progressive 30d/60d/90d creator reach baselines, cross-language EN-to-ZH signal lag clusters across 6 domains and 24 sub-sectors, 9-dimensional creator profiles with Personalized PageRank authority, daily UTC signal digests, AI works showcase, AI/developer perks, X-sourced opportunities, and event-driven `post.breakout` webhooks.

- **Website**: <https://offmedian.com> ([中文](https://offmedian.com/zh))
- **Hosted MCP endpoint**: `https://offmedian.com/mcp` (`POST` Streamable HTTP JSON-RPC 2.0; `GET` returns public capabilities metadata)
- **API & MCP Setup Hub (Personal Keys)**: <https://offmedian.com/agent>
- **Public Documentation Repo**: [offmedian/docs](https://github.com/offmedian/docs)
- **Viral Alerts Webhooks (`post.breakout`)**: <https://offmedian.com/library>
- **Server Card**: <https://offmedian.com/.well-known/mcp/server-card.json>
- **Hosted SKILL.md**: <https://offmedian.com/skill.md>
- **Auth Spec**: <https://offmedian.com/auth.md>
- **llms.txt**: <https://offmedian.com/llms.txt>
- **OpenAPI 3.1**: <https://offmedian.com/openapi.json>
- **Public Feeds (Zero Auth)**: [`/daily/feed.json`](https://offmedian.com/daily/feed.json) · [`/feed.json`](https://offmedian.com/feed.json) · [`/daily/feed.xml`](https://offmedian.com/daily/feed.xml)
- **Methodology & Null-Honesty**: <https://offmedian.com/methodology>
- **Operator & Legal**: [About](https://offmedian.com/about) · [Pricing](https://offmedian.com/pricing) · [Refund](https://offmedian.com/refund) · [Terms](https://offmedian.com/terms) · [Privacy](https://offmedian.com/privacy)

---

## Authentication (Personal Bearer API Key)

1. Sign in at <https://offmedian.com/agent> (Google OAuth or 6-digit email verification code).
2. Create a personal API key (`om_live_<48_hex_chars>`). Keys are stored server-side as SHA-256 digests and can be revoked anytime at `/agent`.
3. Pass `Authorization: Bearer om_live_...` on `POST https://offmedian.com/mcp` (and authenticated `/api/v1/*` endpoints).

Free accounts include 1 active key (`10 req/day`, `50 req/month`, `24h`/`7d` windows, `compact` payloads); Pro accounts (`$9.9/mo`, `$69/yr`, `$9.9` 30-day pass, or `$69` 1-year pass) unlock 5 keys (`1,000 req/day`, `20,000 req/month`, `30d` window, `full` payloads, cursor pagination up to `500` items, and 10 active Viral Alerts rules including HTTP Webhooks). Public syndication feeds (`/daily/feed.json`, `/feed.json`, `/daily/feed.xml`) and `Accept: text/markdown` routes require zero authentication. Non-billable MCP control methods (`initialize`, `ping`, `tools/list`, `resources/list`, static `offmedian://domains` and `offmedian://methodology`, `resolve_date_range`, and ETag `304 Not Modified`) do not deduct quotas. See <https://offmedian.com/auth.md> for full rate-limit details.

---

## Quick Start

### Install Agent Skills (`skills.sh`)

List all skills in this repository:

```bash
npx skills add offmedian/offmedian-mcp --list
```

Install the full OffMedian suite or a focused workflow skill:

```bash
# Full OffMedian MCP + REST + Feeds skill
npx skills add offmedian/offmedian-mcp --skill offmedian-x-intelligence

# Focused: viral X outlier detection, bookmark hooks, and EN-to-ZH signal lag
npx skills add offmedian/offmedian-mcp --skill x-outlier-signal-radar

# Focused: X KOL reach audit, 30d/60d/90d baselines, and sponsorship due diligence
npx skills add offmedian/offmedian-mcp --skill x-creator-reach-audit
```

### Grok Bot (Streamable HTTP MCP + `post.breakout` Webhooks)

Pair Grok Bot's native live X timeline search with OffMedian's quantitative baselines and event-driven breakout triggers:

1. **Connect Streamable HTTP MCP** (`POST https://offmedian.com/mcp`) with your personal `om_live_` Bearer key (template: [`configs/grok-bot.json`](configs/grok-bot.json)):

```json
{
  "mcpServers": {
    "offmedian": {
      "type": "http",
      "url": "https://offmedian.com/mcp",
      "headers": {
        "Authorization": "Bearer om_live_YOUR_PERSONAL_KEY"
      }
    }
  }
}
```

2. **Pair `/library` Viral Alerts Webhooks**: Configure `post.breakout` rules at <https://offmedian.com/library> (scoped to followed creators, any of the 6 domains, or specific `@handle` targets). Generic HTTP webhooks send `POST` JSON with:
   - `X-OffMedian-Event: post.breakout`
   - `X-OffMedian-Event-Key: signal_alert:<tweetId>`
   - `X-OffMedian-Signature: sha256=<HMAC-SHA256(secret, rawBody) hex>` (when a signing secret is set)
3. **Optional HMAC Relay for Bearer-Protected Receivers**: If your inbound Grok Bot endpoint requires a custom `Authorization: Bearer` header, deploy [`examples/grok-bot-webhook-relay.ts`](examples/grok-bot-webhook-relay.ts) as a lightweight Cloudflare Worker to verify `X-OffMedian-Signature`, deduplicate via `X-OffMedian-Event-Key`, and forward with your target Bearer header.

Full walkthrough: [Connect OffMedian to Grok Bot: Automated X Viral Alerts & Creator Baselines](https://offmedian.com/guides/connect-offmedian-to-grok-bot-x-viral-alerts) ([中文](https://offmedian.com/zh/guides/connect-offmedian-to-grok-bot-x-viral-alerts)).

### Meta Muse (Zero-Auth Feeds & Markdown + Secure VM REST)

Meta Muse integrates with OffMedian via two verified paths:

1. **Zero-Auth Quick Start (Feeds + `Accept: text/markdown`)**:
   - JSON Feed 1.1: <https://offmedian.com/daily/feed.json> and `https://offmedian.com/feed.json?window=24h&domain=ai&lang=all&limit=20`
   - RSS 2.0: <https://offmedian.com/daily/feed.xml>
   - Clean Markdown snapshots on any public route with `Accept: text/markdown` (`/daily`, `/topics`, `/creators`, `/domains/ai`, and `/zh/*` mirrors)
2. **Authenticated Secure VM / Custom Connector (`/skill.md` + `/openapi.json` + `/api/v1/*`)**:
   - Store `OFFMEDIAN_API_KEY` (`om_live_...` from <https://offmedian.com/agent>) in Meta Muse's secret environment.
   - Provide <https://offmedian.com/skill.md> and <https://offmedian.com/openapi.json> for schema discovery, and run [`examples/meta-muse-daily-brief.py`](examples/meta-muse-daily-brief.py) (zero external dependencies; Python 3 stdlib only):

```bash
# Zero-auth digest check (fetches /daily/feed.json only)
python3 examples/meta-muse-daily-brief.py

# Full Secure VM brief (/daily/feed.json + /api/v1/hot-posts + /api/v1/topics en_leading)
OFFMEDIAN_API_KEY="om_live_YOUR_PERSONAL_KEY" python3 examples/meta-muse-daily-brief.py --domain ai --limit 10
```

Full walkthrough: [Automate Daily X Trend & KOL Research in Meta Muse with OffMedian API & Feeds](https://offmedian.com/guides/automate-x-research-meta-muse-bot) ([中文](https://offmedian.com/zh/guides/automate-x-research-meta-muse-bot)).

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

---

## Included MCP Tools (10 Read-Only Tools)

Verified against `GET https://offmedian.com/mcp` (`offmedian-intelligence` `v1.2.0`). All tools carry `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, and `openWorldHint: false`. Default `verbosity` is `"compact"` (Markdown + `structuredContent` with `observedAt`, `evidenceId`, `sourceUrls`, `limitations`, `gaps`). Untrusted external X text, quotes, and bios are fenced between `[UNTRUSTED_EXTERNAL_X_CONTENT_START]` and `[UNTRUSTED_EXTERNAL_X_CONTENT_END]`.

- `get_hot_posts`: Filter 24h/7d/30d breakout X posts and full threads by domain, sub-sector, source language (`all|en|zh|ja|ko`), playbook archetype, play tag, or sort (`hot|outlier|bookmarkRate|velocity|latest`).
- `get_rising_topics`: Fetch clustered rising topics, domain/sub-sector mindshare, and EN-to-ZH `signalLag` windows (`signedLagHours`, `en_leading`, `leadEnPost`).
- `get_creator_profile`: Inspect progressive 30d/60d/90d reach baselines, reach efficiency, Personalized PageRank authority score, EarlyLore shipped products, and top hits for an X `@handle`.
- `get_daily_digest`: Read a UTC Daily Signal Digest issue's TL;DR, key storylines, breakout spotlight, tool radar, and EN-to-ZH signal lag table.
- `search_creators`: Query the tracked creator directory by domain, language, tier (`rising|core|flagship|mega`), entity kind, 9D `tags`, role, active days, minimum median views, contact channels, or 7-day follower growth.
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

## Guides & Runnable Examples

### Bilingual Integration Guides

- [Connect OffMedian to Grok Bot: Automated X Viral Alerts & Creator Baselines](https://offmedian.com/guides/connect-offmedian-to-grok-bot-x-viral-alerts) ([中文](https://offmedian.com/zh/guides/connect-offmedian-to-grok-bot-x-viral-alerts))
- [Automate Daily X Trend & KOL Research in Meta Muse with OffMedian API & Feeds](https://offmedian.com/guides/automate-x-research-meta-muse-bot) ([中文](https://offmedian.com/zh/guides/automate-x-research-meta-muse-bot))
- [Grok Bot vs. Meta Muse vs. Claude Code for X Intelligence Automation](https://offmedian.com/guides/grok-bot-vs-meta-muse-vs-claude-code-x-automation) ([中文](https://offmedian.com/zh/guides/grok-bot-vs-meta-muse-vs-claude-code-x-automation))
- [API & MCP Setup Hub (`/agent`)](https://offmedian.com/agent) · [Viral Alerts (`/library`)](https://offmedian.com/library)

### Repository Files

- [`configs/grok-bot.json`](configs/grok-bot.json) — Streamable HTTP MCP config template for Grok Bot
- [`configs/claude-code.md`](configs/claude-code.md) — Claude Code CLI & `.mcp.json` setup
- [`configs/cursor.json`](configs/cursor.json) — Cursor `.cursor/mcp.json` template
- [`configs/claude-desktop.json`](configs/claude-desktop.json) — Claude Desktop `mcp-remote` config
- [`examples/grok-bot-webhook-relay.ts`](examples/grok-bot-webhook-relay.ts) — Cloudflare Worker HMAC-SHA256 verifier, `X-OffMedian-Event-Key` deduplicator, and Bearer relay for `/library` `post.breakout` webhooks
- [`examples/meta-muse-daily-brief.py`](examples/meta-muse-daily-brief.py) — Zero-dependency Python 3 Secure VM script combining `/daily/feed.json`, `/api/v1/hot-posts`, and `/api/v1/topics` (`en_leading`)
- [`skills/offmedian-x-intelligence/SKILL.md`](skills/offmedian-x-intelligence/SKILL.md) — Full OffMedian Agent Skill synced with <https://offmedian.com/skill.md>
- [`skills/x-outlier-signal-radar/SKILL.md`](skills/x-outlier-signal-radar/SKILL.md) — Focused skill for X viral outlier radar & EN-to-ZH signal lag
- [`skills/x-creator-reach-audit/SKILL.md`](skills/x-creator-reach-audit/SKILL.md) — Focused skill for X KOL real reach & sponsorship due diligence

---

## License

[MIT](LICENSE)
