#!/usr/bin/env python3
"""Minimal client for the public InfinitePrompt MCP server.

Usage:
    python3 examples/client.py "a lighthouse at dusk"
    python3 examples/client.py "東京雨夜街頭人像" --mode recombination
"""

import argparse
import json
import urllib.request

ENDPOINT = "https://infinite.aioap.us/mcp"


def build_request(inspiration, mode="mutation"):
    """Build the JSON-RPC tools/call payload for generate_image_prompt."""
    return {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "generate_image_prompt",
            "arguments": {"inspiration": inspiration, "mode": mode},
        },
    }


def extract_text(result):
    """Return the first text block of an MCP tool result, or raise."""
    if result.get("isError"):
        raise RuntimeError(extract_text({**result, "isError": False}))
    for block in result.get("content", []):
        if block.get("type") == "text":
            return block["text"]
    raise ValueError("no text content in tool result")


def call(inspiration, mode="mutation", timeout=180):
    payload = json.dumps(build_request(inspiration, mode)).encode()
    request = urllib.request.Request(
        ENDPOINT,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            # The host's CDN rejects the default urllib user agent.
            "User-Agent": "Mozilla/5.0 (compatible; infiniteprompt-mcp-client/1.0)",
        },
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        body = response.read().decode()
    for line in body.splitlines():
        if line.startswith("data:"):
            body = line[5:].strip()
            break
    return extract_text(json.loads(body)["result"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inspiration", help="short image idea, English or Chinese")
    parser.add_argument(
        "--mode",
        choices=["inheritance", "recombination", "mutation"],
        default="mutation",
    )
    args = parser.parse_args()
    print(call(args.inspiration, args.mode))


if __name__ == "__main__":
    main()
