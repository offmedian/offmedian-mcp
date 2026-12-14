---
name: offmedian-x-intelligence
description: Read-only bilingual (EN + ZH) X outlier radar, rising topic clusters, creator 30d/60d/90d reach baselines, daily digests, AI works showcase, developer perks, and X opportunities via Markdown negotiation, REST /api/v1/*, and Streamable HTTP /mcp.
---

# OffMedian X Intelligence Skill

Base URL: https://offmedian.com

OffMedian is a bilingual (English canonical `/`, Simplified Chinese mirror `/zh/*`) X outlier radar, macro trend analytics hub, and public creator directory across 6 domains (`ai`, `tech`, `indie`, `growth`, `finance`, `web3`) and 24 sub-sectors. All raw X acquisition executes through `ark`.

## 1. Public Markdown Negotiation (`Accept: text/markdown`)

- Send `Accept: text/markdown` on any public route (`/`, `/daily`, `/works`, `/playbooks`, `/playbooks/{launches,growth,traction,teardowns}`, `/domains`, `/domains/{ai,tech,indie,growth,finance,web3}`, `/guides`, `/guides/{slug}`, `/topics`, `/creators`, `/kol/{handle}`, `/perks`, `/opportunities`, `/badge`, `/changelog`, `/compare`, `/compare/{slug}`, `/agent`, `/pricing`, `/about`, `/methodology`, `/privacy`, `/terms`, and `/zh/*` mirrors).
- Responses return `text/markdown; charset=utf-8` in the route locale (`Content-Language: en` or `zh-Hans`), `Vary: Accept`, `X-Robots-Tag: noindex`, and `Link: <canonical>; rel="canonical"`.
- Missing creator profiles (`/kol/{unknown}`), unknown domain hubs (`/domains/{unknown}`), unknown guides (`/guides/{unknown}`), unknown comparisons (`/compare/{unknown}`), and invalid playbook categories (`/playbooks/{unknown}`) return HTTP `404`.

## 2. Authentication (Personal Bearer Key)

- Sign in at https://offmedian.com/agent (Google OAuth or 6-digit email verification code) to create a personal Bearer API key (`om_live_<48_hex_chars>`).
- Pass `Authorization: Bearer om_live_...` on all intelligence `GET /api/v1/*` endpoints and `POST /mcp`.
- Full authentication, rate-limit, and key-handling rules are published at https://offmedian.com/auth.md.

## 3. Streamable HTTP MCP (`/mcp`)

- Server Card: https://offmedian.com/.well-known/mcp/server-card.json
- Endpoint: `POST https://offmedian.com/mcp` (JSON-RPC 2.0, max body 65536 bytes, Bearer `om_live_...` required; `GET https://offmedian.com/mcp` returns public discovery metadata)
- Read-only tools (10 tools; `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false`):
  - `get_hot_posts(window, domain, subDomain, sort, archetype, play, lang, topic, product, threadsOnly, q, limit, cursor, verbosity)`
  - `get_rising_topics(window, domain, subDomain, verbosity)`
  - `get_creator_profile(handle, verbosity)`
  - `get_daily_digest(date, verbosity)`
  - `search_creators(domain, lang, tier, lens, sort, tag, role, hasProducts, q, limit, cursor, verbosity)`
  - `match_creators(description, domain, lang, minFollowers, maxFollowers, activeDays, minMedianViews, hasContact, sharesExternalTools, limit, verbosity)`
  - `list_perks(category, origin, campaign, sort, hasPromo, showExpired, q, verbosity)`
  - `list_opportunities(kind, domain, subDomain, region, remoteOnly, hasCompensation, showExpired, q, limit, cursor, verbosity)`
  - `list_ai_works(kind, tool, q, sort, lang, role, prompt, playable, limit, verbosity)`
  - `resolve_date_range(preset)` (`today` | `yesterday` | `7d` | `30d` | `this_week`)
- Resources:
  - `offmedian://domains` (`application/json`) — 6 domains and 24 sub-sectors
  - `offmedian://methodology` (`text/markdown`) — baseline, PageRank, and null-honesty rules
  - `offmedian://freshness` (`application/json`) — live tracked creator count and latest observation timestamp
- Default tool `verbosity` is `"compact"` (token-efficient Markdown + `structuredContent` with `observedAt`, `evidenceId`, `sourceUrls`, `limitations`, `gaps`); Pro keys can request `verbosity: "full"` on data tools that support it.
- Untrusted external X post text, quotes, and bios are fenced with `[UNTRUSTED_EXTERNAL_X_CONTENT_START]...[UNTRUSTED_EXTERNAL_X_CONTENT_END]`.

## 4. Intelligence REST API (`/api/v1/*`) & Feeds

- OpenAPI 3.1 schema: https://offmedian.com/openapi.json
- API Catalog (RFC 9727): https://offmedian.com/.well-known/api-catalog
- Authenticated GET endpoints (`Authorization: Bearer om_live_...`, weak `ETag` / `If-None-Match` 304):
  - `GET /api/v1/hot-posts`
  - `GET /api/v1/topics`
  - `GET /api/v1/creators`
  - `GET /api/v1/creators/{handle}`
  - `GET /api/v1/daily`
  - `GET /api/v1/perks`
  - `GET /api/v1/opportunities`
  - `GET /api/v1/works`
  - `POST /api/v1/creators/match`
- Public syndication & creator badges (no auth required):
  - https://offmedian.com/daily/feed.xml (RSS 2.0) · https://offmedian.com/daily/feed.json (JSON Feed 1.1) · https://offmedian.com/feed.json (JSON Feed 1.1)
  - https://offmedian.com/badge (interactive generator) · https://offmedian.com/api/v1/badge/kol/{handle}?theme=light|dark&metric=tracked|reach (`image/svg+xml`)
- Bilingual vertical hubs, research guides, changelog & comparisons (EN + `/zh/*`):
  - https://offmedian.com/domains & https://offmedian.com/domains/{ai,tech,indie,growth,finance,web3}
  - https://offmedian.com/guides & https://offmedian.com/guides/{how-to-find-breakout-x-posts,x-creator-reach-efficiency-benchmark,connect-x-intelligence-mcp-claude-cursor,en-to-zh-x-signal-lag-guide,how-to-audit-x-kol-real-reach-before-sponsorship,x-bookmark-to-view-ratio-and-thread-hooks,build-automated-x-trend-alerts-for-product-teams,connect-offmedian-to-grok-bot-x-viral-alerts,automate-x-research-meta-muse-bot,grok-bot-vs-meta-muse-vs-claude-code-x-automation}
  - https://offmedian.com/changelog · https://offmedian.com/compare & https://offmedian.com/compare/{offmedian-vs-tweethunter,offmedian-vs-social-blade,offmedian-vs-x-search,offmedian-vs-typefully,offmedian-vs-superx}

## 5. Null-Honesty & Methodology Guarantees

- Author reach baselines use median views over progressive `30d -> 60d -> 90d` windows and require `>= 5` mature non-reply posts (`original`, `thread`, `quote`).
- Creators with `< 5` qualifying samples preserve `medianViews30d`, `authorMedianViews`, `outlierMultiplier`, and `exposureEfficiencyPct` as `null`.
- Posts without reported bookmark counts preserve `metrics.bookmarks` and `bookmarkRate` as `null`; missing historical follower baselines keep `followersDelta7d` and `followersDelta30d` as `null`. Zero (`0`) is never fabricated for missing metrics.
- Full methodology: https://offmedian.com/methodology (EN) · https://offmedian.com/zh/methodology (ZH).

## 6. Viral Alerts Webhooks & Delivery Channels

- Pro/Enterprise users configure real-time Viral Alert rules at https://offmedian.com/library (EN) or https://offmedian.com/zh/library (ZH) scoped to followed creators, domains (`all`, `ai`, `tech`, `indie`, `growth`, `finance`, `web3`), or specific `@handle` targets, with minimum outlier multiplier, content language (`all`, `zh`, `en`), and minimum view thresholds.
- Supported outbound channels: `email`, `telegram` (`https://api.telegram.org/bot<token>/sendMessage?chat_id=<id>`), `webhook` (auto-formats Slack Block Kit on `hooks.slack.com`, Discord Embeds on `discord.com/api/webhooks/`, or standard JSON for public `http://` / `https://` webhooks), `feishu` (optional `timestamp` + `sign` via `Base64(HMAC-SHA256(timestamp + "\n" + secret, ""))`), and `bark` (compact iOS push payload).
- Generic HTTP Webhook requests use `POST` with `Content-Type: application/json; charset=utf-8`, `X-OffMedian-Event: post.breakout`, `X-OffMedian-Event-Key: signal_alert:<tweetId>`, and optional `X-OffMedian-Signature: sha256=<HMAC-SHA256(secret, rawBody) hex>`.
- Top-level JSON body: `{ eventKey, eventType, sentAt, payload: { alertId, alertName, isTest, tweetId, authorHandle, authorName, domain, outlierMultiplier, views, summary, originalText, remixUrl, replyIntentUrls, aiEnrichment, url, publishedAt } }`.

## 7. Agent Client Connection Patterns (Grok Bot, Meta Muse, Claude Code & Cursor)

- **Grok Bot (Event-Driven + MCP)**: Connect Streamable HTTP `POST https://offmedian.com/mcp` with `Authorization: Bearer om_live_...` (from https://offmedian.com/agent) and pair `/library` Viral Alerts `post.breakout` webhooks (`X-OffMedian-Event`, `X-OffMedian-Event-Key`, `X-OffMedian-Signature: sha256=...`; use a tokenized destination URL directly or a lightweight HMAC-verifying relay when an inbound endpoint requires custom Bearer headers). Guide: https://offmedian.com/guides/connect-offmedian-to-grok-bot-x-viral-alerts.
- **Meta Muse (Zero-Auth Feeds + Secure VM / Custom Connector REST)**: Start with zero-auth `/daily/feed.json`, `/feed.json`, `/daily/feed.xml`, and `Accept: text/markdown` on `/daily`, `/topics`, `/creators`, and `/domains/{domain}`. For authenticated filtering and KOL due diligence in Meta Muse Secure VM or Custom Connectors, supply `https://offmedian.com/skill.md`, `https://offmedian.com/openapi.json`, and a personal `om_live_` Bearer key to call `/api/v1/*`. Guide: https://offmedian.com/guides/automate-x-research-meta-muse-bot.
- **Claude Code & Cursor (Interactive MCP)**: Add `POST https://offmedian.com/mcp` with `Authorization: Bearer om_live_...` to `.mcp.json`. Guide: https://offmedian.com/guides/connect-x-intelligence-mcp-claude-cursor.
- **Architecture Comparison**: Side-by-side matrix comparing Grok Bot, Meta Muse, and Claude Code across triggers, protocols, auth, and team recipes at https://offmedian.com/guides/grok-bot-vs-meta-muse-vs-claude-code-x-automation.
