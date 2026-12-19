# PhoneUse Public API Guide (for beginners)

This API lets programs and AI agents operate your own Android phone.

## How it works

```
You --API key--> Relay server --command--> Your phone (PhoneUse app)
You <--result--- Relay server <--result--- Your phone
```

Your phone can be on home Wi-Fi or mobile data. No port forwarding is needed.

## 1. What you get from the administrator

- **Pairing code** (`PU-XXXXXX-XXXXXX`): a single-use, time-limited code
- **API key** (`puk_...`): the key your program uses. Never show it to anyone

If you do not have these yet, ask the operator for user registration,
a pairing code, and an API key.

## 2. Connect your phone (pairing)

1. Install the PhoneUse app on your phone
2. In the app, go to Settings -> "Network & updates" -> "Connect with a pairing code"
3. Enter the code. Success looks like "Connected. Device ID: dev_..."
4. Note that **device ID (`dev_...`)**
5. Grant the app permissions and press "Start server"
   (keeping the screen on is the most reliable)

## 3. Call the API

```bash
export PHONEUSE_API_KEY=puk_...
export PHONEUSE_DEVICE_ID=dev_...

# List your own devices
curl -H "Authorization: Bearer $PHONEUSE_API_KEY" \
  https://phoneuse-relay.pages.dev/api/v1/me

# Ask for the phone status (waits for the result)
curl -X POST -H "Authorization: Bearer $PHONEUSE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"method":"GET","path":"/health"}' \
  https://phoneuse-relay.pages.dev/api/v1/devices/$PHONEUSE_DEVICE_ID/execute
```

Python and JavaScript samples are in `examples/`.

## Common commands (path)

| path | method | Description |
|---|---|---|
| `/health` | GET | Status check (battery, etc.) |
| `/screen?compact=1` | GET | Current screen text and elements |
| `/screenshot?format=jpeg&scale=0.5` | GET | Screenshot |
| `/click_text` | POST | Find text and tap it `{"text":"Settings"}` |
| `/tap` | POST | Tap coordinates `{"x":500,"y":1000}` |
| `/type` | POST | Type text `{"text":"Hello"}` |
| `/scroll` | POST | Scroll `{"direction":"down"}` |
| `/global` | POST | Back / home `{"action":"back"}` |
| `/open_app` | POST | Launch an app `{"package":"com.android.settings"}` |
| `/notifications` | GET | Notification list |
| `/apps` | GET | App list |
| `/usage` | GET | App usage time |
| `/location` | GET | Current location (when permitted) |
| `/storage` | GET | Storage capacity |
| `/batch` | POST | Run several operations together |

There are 161 features in total. See the specification `openapi.json`
and the MCP `tools/list` for the full set.

## Scopes

- `read`: read only (GET)
- `command`: can also tap, type, and operate the phone
- `mcp`: MCP connection (Claude / ChatGPT / Gemini / DeepSeek DSH / Antigravity, etc.)

## Using it from an AI agent (MCP)

Register this URL and your API key with an MCP-capable AI.

```
URL: https://phoneuse-relay.pages.dev/api/v1/mcp?device_id=dev_...
Header: Authorization: Bearer <your-api-key>
```

## Safety

- API keys are issued per user and can be revoked at any time
- You can only command your own devices (someone else's device returns 404)
- Buttons such as "pay / buy / delete / send" stop unless `confirm: true` is given
- The app never types into password fields
- Exceeding the rate limit (60/minute, 5,000/day by default) returns `429`
- Usage records keep only the command type; bodies, results, and keys are not recorded

## Troubleshooting

- `401 unauthorized`: the API key is wrong or revoked
- `403 insufficient_scope`: missing scope (operating needs `command`)
- `404 device_not_found`: wrong device ID, or someone else's device
- `409 device_busy`: a previous command is still running. Wait a moment
- `429 rate_limited`: rate limit exceeded. Wait `Retry-After` seconds
- No result arrives: check that "Start server" is pressed on the phone
  and the screen is on
