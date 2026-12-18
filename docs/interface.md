# Tool interface reference

Endpoint: `https://infinite.aioap.us/mcp` (Streamable HTTP, no authentication)

## Tool: `generate_image_prompt`

Turns a short image idea into a production-ready image prompt.

### Inputs

| Field | Required | Values |
| --- | --- | --- |
| `inspiration` | yes | Short image idea, English or Chinese |
| `mode` | no | `inheritance`, `recombination`, `mutation` (default) |
| `postText` | no | `auto` (default), `on`, `off` |
| `copyLanguage` | no | `en`, `zh-TW` (defaults by input language) |
| `seed` | no | Existing prompt seed to refine instead of starting fresh |

Example arguments:

```json
{"inspiration": "a lighthouse at dusk, cinematic", "mode": "mutation"}
```

### Output

A JSON result whose first text content block holds the generated prompt in
sections (SUBJECT, SCENE, STYLE & LIGHT, CAMERA, ON-IMAGE TEXT, WATERMARK),
followed by the route/mode used. A call typically takes 10–60 seconds.

### Errors

A result with `isError: true` means generation was rejected; the text names
the reason (for example `STORY_SCENE_INVALID`). Retrying with the same or a
slightly reworded brief usually succeeds. Transport failures are also safe to
retry: the tool stores nothing.
