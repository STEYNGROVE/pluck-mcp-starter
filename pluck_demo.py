"""Read-only Pluck MCP example. No wallet or payment signing."""
import json
import urllib.request
import urllib.error

URL = "https://plucklive.com/api/mcp"

def rpc(method, params, request_id=None, session=None):
    payload = {"jsonrpc": "2.0", "method": method, "params": params}
    if request_id is not None:
        payload["id"] = request_id
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "MCP-Protocol-Version": "2025-03-26"}
    if session:
        headers["MCP-Session-Id"] = session
    req = urllib.request.Request(URL, json.dumps(payload).encode(), headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            raw = response.read(2_000_001)
            if len(raw) > 2_000_000:
                raise RuntimeError("Response too large")
            if not raw:
                return {}, response.headers.get("MCP-Session-Id")
            if "text/event-stream" in response.headers.get("Content-Type", ""):
                messages = [json.loads(line[5:].strip()) for line in raw.decode().splitlines() if line.startswith("data:") and line[5:].strip()]
                data = next((m for m in messages if m.get("id") == request_id), {})
            else:
                data = json.loads(raw)
            if "error" in data or data.get("result", {}).get("isError"):
                raise RuntimeError(str(data))
            return data, response.headers.get("MCP-Session-Id")
    except urllib.error.HTTPError as exc:
        if exc.code == 402:
            raise RuntimeError("Payment required; stopped without signing") from exc
        raise

def main():
    init, session = rpc("initialize", {"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"pluck-starter","version":"1.0.0"}}, 1)
    print(json.dumps(init))
    rpc("notifications/initialized", {}, session=session)
    listing, _ = rpc("tools/list", {}, 2, session)
    names = {t["name"] for t in listing["result"]["tools"]}
    print("Tools discovered:", len(names))
    for i, name in enumerate(("extract_url_markdown", "audit_seo_geo_meta"), 3):
        if name not in names:
            raise RuntimeError("Missing tool: " + name)
        result, _ = rpc("tools/call", {"name":name,"arguments":{"url":"https://prime8pixels.pages.dev"}}, i, session)
        print(json.dumps(result))

if __name__ == "__main__":
    main()
