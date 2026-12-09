# Pluck MCP starter

Built as an open-source example for a Pluck Taskmarket bounty.

A dependency-free Python example for discovering Pluck MCP tools and running website extraction and SEO audits. See [Pluck](https://plucklive.com) and [agent documentation](https://plucklive.com/agents).

## Run

Requires Python 3 and internet access.

```sh
python3 pluck_demo.py
```

For Claude Code:

```sh
claude mcp add --transport http pluck https://plucklive.com/api/mcp
```

For Codex:

```sh
codex mcp add pluck --url https://plucklive.com/api/mcp
```

## Observed live results, 2026-12-09

Owner Termux curl calls initialized MCP 1.2.0 (protocol 2025-03-26), discovered 20 tools, extracted 550 words from prime8pixels in 119 ms reported latency, and received an SEO score of 62/C in 232 ms. [Selected actual JSON fields](evidence/2026-12-09.json). These observations came from curl, not the new Python wrapper, which subsequently passed a live owner Termux run: 21 tools discovered, extraction 93 ms, SEO audit 73 ms. See [Python execution evidence](evidence/python-live-2026-12-09.json).

## Boundaries

No wallet, payment signature or automatic payment is implemented. HTTP 402 stops execution. Tool availability and pricing can change. The SEO score is Pluck's own heuristic, not a search ranking guarantee. Only public URLs should be supplied. MIT license applies to this example code, not third-party services.
