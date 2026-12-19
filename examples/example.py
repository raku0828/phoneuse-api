#!/usr/bin/env python3
"""Minimal PhoneUse Public API sample (standard library only).

Usage:
  export PHONEUSE_API_KEY=puk_...
  export PHONEUSE_DEVICE_ID=dev_...   # device ID from the app/administrator after pairing
  python3 example.py
"""
import json, os, sys, urllib.request

BASE = os.environ.get("PHONEUSE_BASE", "https://phoneuse-relay.pages.dev")
KEY = os.environ.get("PHONEUSE_API_KEY", "")
DEVICE = os.environ.get("PHONEUSE_DEVICE_ID", "")
if not KEY or not DEVICE:
    sys.exit("Set PHONEUSE_API_KEY and PHONEUSE_DEVICE_ID")

def call(method, path, body=None):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"authorization": f"Bearer {KEY}",
                 "content-type": "application/json"},
        method=method)
    with urllib.request.urlopen(req, timeout=100) as r:
        return json.loads(r.read().decode())

# List your own devices
print(call("GET", "/api/v1/me"))

# Ask for the phone status (waits for the result)
print(call("POST", f"/api/v1/devices/{DEVICE}/execute",
           {"method": "GET", "path": "/health"}))

# Read the screen text
print(call("POST", f"/api/v1/devices/{DEVICE}/execute",
           {"method": "GET", "path": "/screen?compact=1"}))

# Example: find text and tap it (requires the command scope)
# print(call("POST", f"/api/v1/devices/{DEVICE}/execute",
#            {"method": "POST", "path": "/click_text",
#             "body": {"text": "Settings"}}))
