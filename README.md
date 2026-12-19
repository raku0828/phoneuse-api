# PhoneUse — Let an AI agent operate your Android phone

**PhoneUse** is an Android app, a relay server, and a public API that let
AI agents and programs safely operate your own Android phone.

"Look at the screen and use this app", "Organize my photos", "Check my
notifications" — an AI agent can carry out requests like these on your phone.

```
+--------------+   API key    +--------------+   command   +--------------+
| AI agent     | -----------> | Relay server | ----------> | Your phone   |
| / program    | <----------- | (Cloudflare) | <---------- | PhoneUse app |
+--------------+    result    +--------------+   result    +--------------+
        No port forwarding. Works on home Wi-Fi and mobile data.
```

## What it can do (161 features)

### Screen control
- Read screen text and elements, take screenshots
- Tap, tap by text, swipe, scroll, type text
- Back, home, notification panel, launch apps, batch operations

### Files and organizing
- Organize photos, videos, screenshots, documents, and downloads by year/month or type
- Search, list, move, copy, rename, compress/extract, trash
- Duplicate detection, large-file detection, receipt OCR naming, organize by place

### Phone information
- App list, usage time, storage, notifications, contacts, calendar, location
- SMS, call history, clipboard, Wi-Fi/Bluetooth, sensors
- Battery details (health, charge cycles, capacity %) and device inspection reports

### Recognition and AI
- Japanese OCR, image labeling, face count and position (no person identification)
- QR/barcode reading, speech transcription, document type classification, translation

### Automation and safety
- Scheduled and conditional runs, undo, automatic backup, operation history
- "Pay / buy / delete / send" buttons stop unless confirmed
- Never types into password fields. Never touches system or key files
- Permissions can be switched on/off per item. Disabled items cannot be read

## Supported AI agents

Any MCP (Model Context Protocol) capable AI can connect directly.

| AI | How to connect |
|---|---|
| Muse / Claude Code / Claude Desktop | MCP |
| ChatGPT | MCP (connector) |
| Gemini / Gemini CLI | MCP |
| DeepSeek (DSH / DeepSeek Harness) | MCP (cordis.patch.yml) |
| Google Antigravity | MCP (mcp_config.json) |
| Kimi / Grok / Cue and others | Code execution or API |
| Your own program | Public API (REST) / MCP |

## Quick start (users)

1. Get a **pairing code** and an **API key** from the administrator
2. Install the PhoneUse app and enter the code under Settings -> "Connect with a pairing code"
3. Note your device ID (`dev_...`) and press "Start server"
4. Call the API:

```bash
curl -X POST -H "Authorization: Bearer <your-api-key>" \
  -H "Content-Type: application/json" \
  -d '{"method":"GET","path":"/health"}' \
  https://phoneuse-relay.pages.dev/api/v1/devices/dev_.../execute
```

See [docs/guide.md](docs/guide.md) and the specification
[openapi.json](openapi.json) for details.
Python and JavaScript samples are in [examples/](examples/).

## Public API security design

- **Per-user keys, issued and revoked individually.** Only a hash is stored;
  the key is shown once at issuance
- **Phone and API key are separate:** the device token (`pud_...`) and the
  API key (`puk_...`) are different things
- **Ownership checks:** you can only command your own devices
  (someone else's device returns 404)
- **Scopes:** `read` (read only) / `command` (operate) / `mcp`
- **Rate limits:** 60 requests/minute and 5,000/day by default.
  Exceeding them returns `429` with `Retry-After`
- **Usage records:** only the command type is kept for 90 days.
  Bodies, results, and keys are never recorded
- **Pairing codes:** single-use, time-limited, brute-force protected
  (10 attempts per hour)

## For operators (administrators)

You can register users and issue/revoke pairing codes and API keys, and
review usage records. See [docs/admin.md](docs/admin.md) for the admin CLI
and procedures.

## Compatibility

- Android 8.0 (API 26) and later
- Major makers: Samsung / Pixel / Xiaomi / Sony / Sharp / OPPO / OnePlus
  (with per-maker battery and auto-start guidance)
- Japanese, English, and Chinese UI; dark mode; tablet support

## Honest limitations

- Screen recording, app install/uninstall, and permission changes require a
  confirmation tap on the phone due to Android rules (cannot be fully automated)
- IMEI, definitive virus detection, and the official battery degradation
  rate cannot be obtained by a normal app
- While the server is stopped or the screen is off, responses may be
  delayed or not arrive

## About this repository

This is the public API specification, guide, and sample code.
It contains no secrets.
