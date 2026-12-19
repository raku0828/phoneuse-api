# For operators: managing users

With the master secret (`x-relay-secret`), an administrator can issue and
revoke users, pairing codes, and API keys, and review usage records.

## CLI (recommended)

```bash
export PHONEUSE_RELAY_SECRET=<master-secret>
python3 client/public_api_admin.py create-user "Alice"   # prints a user_id
python3 client/public_api_admin.py pairing-code usr_xxx  # code shown once
python3 client/public_api_admin.py create-key usr_xxx --scopes read,command,mcp
python3 client/public_api_admin.py users
python3 client/public_api_admin.py keys usr_xxx
python3 client/public_api_admin.py revoke-key key_xxx
python3 client/public_api_admin.py revoke-device dev_xxx
python3 client/public_api_admin.py disable-user usr_xxx  # --enable to restore
python3 client/public_api_admin.py usage usr_xxx
```

Give each user a pairing code (15-minute expiry by default) and an API key.
Both are shown only once at issuance. Reissuing invalidates the old one.

## Directly via the API

See `/api/v1/admin/*` in `openapi.json`.

## Deployment notes

- Set the relay server master secret in the Cloudflare Pages environment
  variable `RELAY_SECRET` (when set, it takes precedence).
- User registration is administrator-issued only. Open self-registration is
  intentionally not provided (abuse and brute-force protection). If public
  registration becomes necessary, add email verification or invitations.
