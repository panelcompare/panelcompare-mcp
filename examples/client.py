"""Minimal PanelCompare MCP client, Python standard library only.

    python client.py                          # market totals
    python client.py instagram followers      # cheapest offers for one service
"""
import json
import sys
import urllib.request

URL = "https://panelcompare.com/mcp"


def call(method, params=None, id_=1):
    body = json.dumps({"jsonrpc": "2.0", "id": id_, "method": method, "params": params or {}}).encode()
    req = urllib.request.Request(
        URL,
        data=body,
        headers={
            "content-type": "application/json",
            "accept": "application/json, text/event-stream",
            # Python's default User-Agent is refused by the site's bot filter; name your client.
            "user-agent": "panelcompare-mcp-example/1.0 (+https://github.com/panelcompare/panelcompare-mcp)",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as res:
        msg = json.load(res)
    if "error" in msg:
        raise RuntimeError(msg["error"])
    return msg["result"]


def tool(name, **arguments):
    result = call("tools/call", {"name": name, "arguments": arguments})
    return json.loads(result["content"][0]["text"])


if __name__ == "__main__":
    if len(sys.argv) == 3:
        data = tool("compare_service_prices", platform=sys.argv[1], service=sys.argv[2], limit=10)
        idx = data["priceIndex"]
        print(f"{data['service']['name']}: median ${idx['medianPer1000']} per 1,000 across {idx['panelsSampled']} panels")
        for o in data["offers"]:
            print(f"  ${o['pricePer1000']:<8} {o['panel']['name']:<28} {o['panel']['url']}")
    else:
        print(json.dumps(tool("market_stats"), indent=2))
