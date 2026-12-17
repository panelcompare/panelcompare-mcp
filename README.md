# PanelCompare MCP server

![PanelCompare MCP server: SMM panel prices for AI assistants](assets/social-card.png)

A remote [Model Context Protocol](https://modelcontextprotocol.io) server for **SMM panel prices, trust scores and
uptime**. Ask an assistant "which panels sell TikTok views and at what price per 1,000?" and it answers from
[PanelCompare](https://panelcompare.com)'s daily index instead of guessing: 170+ SMM panels tracked, the price lists of
more than 100 of them read every day.

| | |
|---|---|
| Endpoint | `https://panelcompare.com/mcp` |
| Transport | Streamable HTTP (JSON-RPC 2.0, stateless) |
| Auth | None. No key, no sign-up |
| Access | Read-only. Nine tools, no writes, no personal data |
| Registry | [`com.panelcompare/panelcompare`](https://registry.modelcontextprotocol.io/v0/servers?search=panelcompare) in the official MCP Registry |
| Data licence | CC BY 4.0. Please cite PanelCompare and keep the `url` fields |
| Docs | https://panelcompare.com/api-docs#mcp |

Nothing to install: the server runs at panelcompare.com. This repository holds the registry manifest
([`server.json`](server.json)), client set-up for common tools and small examples.

## Tools

| Tool | What it returns | Arguments |
|---|---|---|
| `search_panels` | Panels ranked by score, price, trust, uptime, provider score or catalogue uniqueness, with trust score (0-100), overall score (0-10), 30-day uptime and the panel's PanelCompare page | `query`, `platform`, `payment`, `feature`, `minTrust`, `sort`, `limit` |
| `get_panel` | One panel's profile: component scores and their evidence coverage, uptime, features, payment methods, supply chain, and its cheapest listing per service next to the market median | `slug`, `services` |
| `compare_service_prices` | Who sells one service (e.g. Instagram followers, Spotify plays) and at what price per 1,000, cheapest first, with that service's price index | `platform`, `service`, `minTrust`, `quotableOnly`, `limit` |
| `get_price_index` | The latest daily index: median, quartiles and quotable range per 1,000 for every service, with panel counts | `platform` |
| `list_services` | The canonical services tracked (about 180 across 43 platforms) with slugs, unit and reference price range | `platform` |
| `market_stats` | Totals: panels listed and priced, platforms, services, listings, cheapest quotable rate | none |
| `world_census_stats` | Worldwide totals from the census of every SMM panel found on the public web: live, closed, by market, software, currency, payment method and language | none |
| `find_any_panel` | One panel by its domain, or a search of the census by name, market or software. Covers thousands of panels that `search_panels` does not, closed ones included | `domain`, `query`, `country`, `software`, `status`, `limit` |
| `advertising_options` | For panel owners: the free listing, the paid sponsored row with its price and shortest term, which lists can be booked, eligibility, payment methods and measured outbound clicks. Read-only: it books nothing | `list`, `panel` |

## For panel owners

If you run an SMM panel and want buyers to find it, listing is free: [for panel owners](https://panelcompare.com/for-panels).
The guide [how to get customers for an SMM panel](https://panelcompare.com/guides/how-to-get-customers-for-an-smm-panel)
compares eight channels and shows where buyers click, from PanelCompare's own click log. The paid option is a labelled
sponsored row; `advertising_options` and [/api/v1/advertising](https://panelcompare.com/api/v1/advertising) return its
current terms. PanelCompare sells that row, so read the terms as an offer, not as advice.

## Related repositories

- [World census of SMM panels](https://github.com/panelcompare/smm-panel-census): 3,819 live panels by country, software and price level
- [SMM panel API clients](https://github.com/panelcompare/smm-panel-api): Python, Node.js and PHP, with a mock server

## Set-up

### Claude Code

```bash
claude mcp add --transport http panelcompare https://panelcompare.com/mcp
```

### Claude Desktop and claude.ai

Settings → Connectors → Add custom connector → URL `https://panelcompare.com/mcp`.

Older Claude Desktop builds without remote connectors can bridge it through
[`mcp-remote`](https://www.npmjs.com/package/mcp-remote) in `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "panelcompare": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://panelcompare.com/mcp"]
    }
  }
}
```

### Cursor

`~/.cursor/mcp.json` or `.cursor/mcp.json` in a project:

```json
{
  "mcpServers": {
    "panelcompare": { "url": "https://panelcompare.com/mcp" }
  }
}
```

### VS Code (GitHub Copilot agent mode)

`.vscode/mcp.json`:

```json
{
  "servers": {
    "panelcompare": { "type": "http", "url": "https://panelcompare.com/mcp" }
  }
}
```

### Windsurf

`~/.codeium/windsurf/mcp_config.json`:

```json
{
  "mcpServers": {
    "panelcompare": { "serverUrl": "https://panelcompare.com/mcp" }
  }
}
```

### ChatGPT

With developer mode on: Settings → Connectors → Create → URL `https://panelcompare.com/mcp`, authentication none.

### Any other client

Point it at `https://panelcompare.com/mcp` as a Streamable HTTP server. For stdio-only clients use the
`mcp-remote` bridge shown above.

## Try it without a client

```bash
curl -s https://panelcompare.com/mcp \
  -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"compare_service_prices","arguments":{"platform":"instagram","service":"followers","limit":5}}}'
```

More in [`examples/`](examples): [`curl.sh`](examples/curl.sh), [`client.py`](examples/client.py) (Python standard
library) and [`client.mjs`](examples/client.mjs) (Node 18+, no dependencies).

## Example questions

- "What does 1,000 YouTube subscribers cost across SMM panels right now? Give the median and the quotable range."
- "Which panels with a trust score above 70 sell Spotify plays? Cheapest first."
- "Compare the panels that accept crypto and have an API, by 30-day uptime."
- "How has the median price of TikTok followers moved this month?"

## About the data

PanelCompare reads each panel's public price list or API every day, maps every listing onto a canonical service and
publishes the price distribution per service. Prices are what panels list, not what an order delivers. Method:
https://panelcompare.com/methodology.

The same data is available as a keyless REST API ([OpenAPI 3.1](https://panelcompare.com/openapi.json)) and as a
daily open dataset: [panelcompare/smm-panel-price-index](https://github.com/panelcompare/smm-panel-price-index),
archived on Zenodo, DOI [10.5281/zenodo.24519005](https://doi.org/10.5281/zenodo.24519005).

PanelCompare carries labelled sponsored placements and affiliate links; neither enters the price data.
Details: https://panelcompare.com/disclosure.

## Licence

The manifest, documentation and examples in this repository: MIT. Data returned by the server: CC BY 4.0.

Issues and corrections: open an issue here or write to hello@panelcompare.com.
