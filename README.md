# InfinitePrompt MCP Client

Turn one short idea into a production-ready AI image prompt, from any
MCP-compatible assistant.

This repository contains documentation and a small, dependency-free Python
client for the public InfinitePrompt MCP server. The server itself is hosted
by CentaurusA AI LLC; this client code and documentation are open source
(see [LICENSE](LICENSE)).

## What it does

The server exposes one tool, `generate_image_prompt`. Give it a brief in
English or Chinese — for example "a lighthouse at dusk, cinematic" — and it
returns a structured prompt (subject, scene, style and light, camera,
on-image text) ready to paste into Midjourney, FLUX, DALL-E, Nano Banana or
similar image models. Three evolution modes are available: `inheritance`,
`recombination` and `mutation` (default).

## Use it from an MCP client

Point any Streamable HTTP MCP client at the public endpoint — no API key or
sign-up is required:

```
https://infinite.aioap.us/mcp
```

The same server is listed in the official MCP Registry as
`io.github.aioaeus/infiniteprompt`.

## Use the Python example

Requires Python 3.10+. No third-party packages.

```bash
python3 examples/client.py "東京雨夜街頭人像"
python3 examples/client.py "a lighthouse at dusk" --mode recombination
```

## Documentation

- [Tool interface reference](docs/interface.md) — inputs, outputs, errors.
- [Contributing](CONTRIBUTING.md) — how to report bugs and send changes.
- [Security policy](SECURITY.md) — how to report a vulnerability.
- [Changelog](CHANGELOG.md)

## Feedback and contributing

Bug reports and feature requests go to this repository's GitHub Issues.
Pull requests are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

## About

InfinitePrompt is a creative AI platform by CentaurusA AI LLC:
one idea in, infinite creativity out. Try it at https://infiniteprompt.us
