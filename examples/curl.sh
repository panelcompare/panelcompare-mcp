#!/usr/bin/env sh
# PanelCompare MCP over plain HTTP: no key, no session. Each call is one JSON-RPC request.
URL=https://panelcompare.com/mcp
H1='content-type: application/json'
H2='accept: application/json, text/event-stream'

# List the tools
curl -s "$URL" -H "$H1" -H "$H2" -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
echo

# Market totals
curl -s "$URL" -H "$H1" -H "$H2" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"market_stats","arguments":{}}}'
echo

# Cheapest five quotable offers for TikTok views
curl -s "$URL" -H "$H1" -H "$H2" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"compare_service_prices","arguments":{"platform":"tiktok","service":"views","limit":5}}}'
echo
