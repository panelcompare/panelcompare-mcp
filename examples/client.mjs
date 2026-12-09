// Minimal PanelCompare MCP client for Node 18+ (built-in fetch, no dependencies).
//   node client.mjs                      -> market totals
//   node client.mjs spotify plays        -> cheapest offers for one service
const URL = 'https://panelcompare.com/mcp';

async function tool(name, args = {}) {
  const res = await fetch(URL, {
    method: 'POST',
    headers: { 'content-type': 'application/json', accept: 'application/json, text/event-stream' },
    body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/call', params: { name, arguments: args } }),
  });
  const msg = await res.json();
  if (msg.error) throw new Error(JSON.stringify(msg.error));
  return JSON.parse(msg.result.content[0].text);
}

const [platform, service] = process.argv.slice(2);
if (platform && service) {
  const data = await tool('compare_service_prices', { platform, service, limit: 10 });
  const idx = data.priceIndex;
  console.log(`${data.service.name}: median $${idx.medianPer1000} per 1,000 across ${idx.panelsSampled} panels`);
  for (const o of data.offers) console.log(`  $${o.pricePer1000}\t${o.panel.name}\t${o.panel.url}`);
} else {
  console.log(JSON.stringify(await tool('market_stats'), null, 2));
}
