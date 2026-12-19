#!/usr/bin/env python3
"""PhoneUse Public API の最小サンプル(標準ライブラリだけ)。

使い方:
  export PHONEUSE_API_KEY=puk_...        # 管理者からもらったAPIキー
  export PHONEUSE_DEVICE_ID=dev_...      # ペアリング後にアプリ/管理者から聞く端末ID
  python3 example.py
"""
import json, os, sys, urllib.request

BASE = os.environ.get("PHONEUSE_BASE", "https://phoneuse-relay.pages.dev")
KEY = os.environ.get("PHONEUSE_API_KEY", "")
DEVICE = os.environ.get("PHONEUSE_DEVICE_ID", "")
if not KEY or not DEVICE:
    sys.exit("PHONEUSE_API_KEY と PHONEUSE_DEVICE_ID を設定してください")

def call(method, path, body=None):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"authorization": f"Bearer {KEY}",
                 "content-type": "application/json"},
        method=method)
    with urllib.request.urlopen(req, timeout=100) as r:
        return json.loads(r.read().decode())

# 自分の端末一覧
print(call("GET", "/api/v1/me"))

# スマホの状態を聞く(結果まで待つ)
print(call("POST", f"/api/v1/devices/{DEVICE}/execute",
           {"method": "GET", "path": "/health"}))

# 画面の文字を読む
print(call("POST", f"/api/v1/devices/{DEVICE}/execute",
           {"method": "GET", "path": "/screen?compact=1"}))

# 文字で探してタップする例(scope=command が必要)
# print(call("POST", f"/api/v1/devices/{DEVICE}/execute",
#            {"method": "POST", "path": "/click_text",
#             "body": {"text": "設定"}}))
