---
name: offmedian-x-intelligence
description: Read-only bilingual (EN + ZH) X outlier radar, rising topic clusters, creator 30d/60d/90d reach baselines, daily digests, developer perks, and X opportunities via Markdown negotiation, REST /api/v1/*, and Streamable HTTP /mcp.
---

# OffMedian X Intelligence Skill

Base URL: https://offmedian.com

OffMedian is a bilingual (English canonical `/`, Simplified Chinese mirror `/zh/*`) X outlier radar, macro trend analytics hub, and public creator directory across 6 domains (`ai`, `tech`, `indie`, `growth`, `finance`, `web3`) and 24 sub-sectors. All raw X acquisition executes through `ark`.

## 1. Public Markdown Negotiation (`Accept: text/markdown`)

- Send `Accept: text/markdown` on any public route (`/`, `/daily`, `/playbooks`, `/playbooks/{launches,growth,traction,teardowns}`, `/domains`, `/domains/{ai,tech,indie,growth,finance,web3}`, `/guides`, `/guides/{slug}`, `/topics`, `/creators`, `/kol/{handle}`, `/perks`, `/opportunities`, `/badge`, `/changelog`, `/compare`, `/compare/{slug}`, `/agent`, `/pricing`, `/about`, `/methodology`, `/privacy`, `/terms`, and `/zh/*` mirrors).
- Responses return `text/markdown; charset=utf-8` in the route locale (`Content-Language: en` or `zh-Hans`), `Vary: Accept`, `X-Robots-Tag: noindex`, and `Link: <canonical>; rel="canonical"`.
- Missing creator profiles (`/kol/{unknown}`), unknown domain hubs (`/domains/{unknown}`), unknown guides (`/guides/{unknown}`), unknown comparisons (`/compare/{unknown}`), and invalid playbook categories (`/playbooks/{unknown}`) return HTTP `404`.

## 2. Authentication (Personal Bearer Key)

- Sign in at https://offmedian.com/agent (Google OAuth or 6-digit email verification code) to create a personal Bearer API key (`om_live_<48_hex_chars>`).
- Pass `Authorization: Bearer om_live_...` on all intelligence `GET /api/v1/*` endpoints and `POST /mcp`.
- Full authentication, rate-limit, and key-handling rules are published at https://offmedian.com/auth.md.

## 3. Streamable HTTP MCP (`/mcp`)

- Server Card: https://offmedian.com/.well-known/mcp/server-card.json
- Endpoint: `POST https://offmedian.com/mcp` (JSON-RPC 2.0, max body 65536 bytes, Bearer `om_live_...` required; `GET https://offmedian.com/mcp` returns public discovery metadata)
- Read-only tools (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false`):
  - `get_hot_posts(window, domain, subDomain, sort, archetype, play, lang, topic, product, threadsOnly, q, limit, cursor, verbosity)`
  - `get_rising_topics(window, domain, subDomain, verbosity)`
  - `get_creator_profile(handle, verbosity)`
  - `get_daily_digest(date, verbosity)`
  - `search_creators(domain, lang, tier, lens, sort, tag, role, hasProducts, q, limit, cursor, verbosity)`
  - `match_creators(description, domain, lang, minFollowers, maxFollowers, activeDays, minMedianViews, hasContact, sharesExternalTools, limit, verbosity)`
  - `list_perks(category, origin, sort, hasPromo, showExpired, q, verbosity)`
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
- Public syndication & creator badges (no auth required):
  - https://offmedian.com/daily/feed.xml (RSS 2.0) · https://offmedian.com/daily/feed.json (JSON Feed 1.1) · https://offmedian.com/feed.json (JSON Feed 1.1)
  - https://offmedian.com/badge (interactive generator) · https://offmedian.com/api/v1/badge/kol/{handle}?theme=light|dark&metric=tracked|reach (`image/svg+xml`)
- Bilingual vertical hubs, research guides, changelog & comparisons (EN + `/zh/*`):
  - https://offmedian.com/domains & https://offmedian.com/domains/{ai,tech,indie,growth,finance,web3}
  - https://offmedian.com/guides & https://offmedian.com/guides/{how-to-find-breakout-x-posts,x-creator-reach-efficiency-benchmark,connect-x-intelligence-mcp-claude-cursor,en-to-zh-x-signal-lag-guide}
  - https://offmedian.com/changelog · https://offmedian.com/compare & https://offmedian.com/compare/{offmedian-vs-tweethunter,offmedian-vs-social-blade,offmedian-vs-x-search}

## 5. Null-Honesty & Methodology Guarantees

- Author reach baselines use median views over progressive `30d -> 60d -> 90d` windows and require `>= 5` mature non-reply posts (`original`, `thread`, `quote`).
- Creators with `< 5` qualifying samples preserve `medianViews30d`, `authorMedianViews`, `outlierMultiplier`, and `exposureEfficiencyPct` as `null`.
- Posts without reported bookmark counts preserve `metrics.bookmarks` and `bookmarkRate` as `null`; missing historical follower baselines keep `followersDelta7d` and `followersDelta30d` as `null`. Zero (`0`) is never fabricated for missing metrics.
- Full methodology: https://offmedian.com/methodology (EN) · https://offmedian.com/zh/methodology (ZH).
