# OffMedian MCP for Claude Code

1. Sign in at <https://offmedian.com/agent> (Google OAuth or 6-digit email verification code) to create a personal API key (`om_live_<48_hex_chars>`).

2. Add the Streamable HTTP server via the Claude Code CLI:

```bash
claude mcp add --transport http offmedian https://offmedian.com/mcp \
  --header "Authorization: Bearer om_live_YOUR_PERSONAL_KEY"
```

3. Or add it directly to `.mcp.json` in your project root:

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
