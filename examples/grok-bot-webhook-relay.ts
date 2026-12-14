/**
 * Lightweight Cloudflare Worker relay for OffMedian `/library` `post.breakout` webhooks.
 *
 * Verifies `X-OffMedian-Signature: sha256=<hex>` over the raw UTF-8 body using Web Crypto
 * HMAC-SHA256 with constant-time comparison, deduplicates delivery via
 * `X-OffMedian-Event-Key` (optional Cloudflare KV `SEEN_EVENTS` + in-isolate fallback),
 * and forwards the verified JSON payload with a custom `Authorization: Bearer` header.
 *
 * Guide: https://offmedian.com/guides/connect-offmedian-to-grok-bot-x-viral-alerts
 */

export interface KvLike {
  get(key: string): Promise<string | null>
  put(key: string, value: string, options?: { expirationTtl?: number }): Promise<void>
}

export interface Env {
  OFFMEDIAN_WEBHOOK_SECRET: string
  GROK_RELAY_URL: string
  GROK_RELAY_TOKEN: string
  SEEN_EVENTS?: KvLike
}

export interface OffMedianBreakoutEnvelope {
  eventKey: string
  eventType: string
  sentAt: string
  payload: Record<string, unknown>
}

const MAX_IN_MEMORY_KEYS = 512
const DEDUPE_TTL_SECONDS = 60 * 60 * 24 // 24 hours
const seenInMemory = new Set<string>()

function timingSafeEqualHex(a: string, b: string): boolean {
  if (a.length !== b.length) return false
  let diff = 0
  for (let i = 0; i < a.length; i += 1) {
    diff |= a.charCodeAt(i) ^ b.charCodeAt(i)
  }
  return diff === 0
}

async function computeHmacSha256Hex(secret: string, rawBody: string): Promise<string> {
  const encoder = new TextEncoder()
  const cryptoKey = await crypto.subtle.importKey(
    'raw',
    encoder.encode(secret),
    { name: 'HMAC', hash: 'SHA-256' },
    false,
    ['sign'],
  )
  const signature = await crypto.subtle.sign('HMAC', cryptoKey, encoder.encode(rawBody))
  return Array.from(new Uint8Array(signature), (b) => b.toString(16).padStart(2, '0')).join('')
}

async function isDuplicateEvent(eventKey: string, kv?: KvLike): Promise<boolean> {
  if (!eventKey) return false
  if (kv) {
    const existing = await kv.get(`seen:${eventKey}`)
    return existing !== null
  }
  return seenInMemory.has(eventKey)
}

async function markEventSeen(eventKey: string, kv?: KvLike): Promise<void> {
  if (!eventKey) return
  if (kv) {
    await kv.put(`seen:${eventKey}`, '1', { expirationTtl: DEDUPE_TTL_SECONDS })
    return
  }
  if (seenInMemory.size >= MAX_IN_MEMORY_KEYS) {
    const oldest = seenInMemory.values().next().value
    if (oldest !== undefined) seenInMemory.delete(oldest)
  }
  seenInMemory.add(eventKey)
}

export async function handleOffMedianBreakout(request: Request, env: Env): Promise<Response> {
  if (request.method !== 'POST') {
    return new Response('Method Not Allowed', { status: 405 })
  }

  const eventHeader = request.headers.get('X-OffMedian-Event') ?? ''
  if (eventHeader !== 'post.breakout') {
    return new Response('Unsupported event type', { status: 400 })
  }

  const rawBody = await request.text()
  const signatureHeader = request.headers.get('X-OffMedian-Signature') ?? ''
  const expectedSignature = `sha256=${await computeHmacSha256Hex(env.OFFMEDIAN_WEBHOOK_SECRET, rawBody)}`

  if (!timingSafeEqualHex(signatureHeader, expectedSignature)) {
    return new Response('Invalid signature', { status: 401 })
  }

  let envelope: OffMedianBreakoutEnvelope
  try {
    envelope = JSON.parse(rawBody) as OffMedianBreakoutEnvelope
  } catch {
    return new Response('Invalid JSON body', { status: 400 })
  }

  const eventKey = request.headers.get('X-OffMedian-Event-Key') || envelope.eventKey || ''
  if (await isDuplicateEvent(eventKey, env.SEEN_EVENTS)) {
    return new Response(JSON.stringify({ ok: true, deduplicated: true, eventKey }), {
      status: 200,
      headers: { 'Content-Type': 'application/json' },
    })
  }

  const relayResponse = await fetch(env.GROK_RELAY_URL, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      Authorization: `Bearer ${env.GROK_RELAY_TOKEN}`,
      ...(eventKey ? { 'X-Idempotency-Key': eventKey } : {}),
    },
    body: JSON.stringify({
      source: 'offmedian',
      eventKey,
      eventType: envelope.eventType,
      sentAt: envelope.sentAt,
      payload: envelope.payload,
    }),
  })

  if (!relayResponse.ok) {
    return new Response(`Relay upstream returned ${relayResponse.status}`, { status: 502 })
  }

  await markEventSeen(eventKey, env.SEEN_EVENTS)

  return new Response(JSON.stringify({ ok: true, forwarded: true, eventKey }), {
    status: 200,
    headers: { 'Content-Type': 'application/json' },
  })
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    return handleOffMedianBreakout(request, env)
  },
}
