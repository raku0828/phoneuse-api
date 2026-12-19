# 運営者向け:利用者の管理

管理者はマスター合言葉(`x-relay-secret`)で、利用者・ペアリングコード・
APIキーを発行/失効し、利用記録を確認できます。

## CLI(推奨)

```bash
export PHONEUSE_RELAY_SECRET=<マスター合言葉>
python3 client/public_api_admin.py create-user "山田さん"     # user_id が出る
python3 client/public_api_admin.py pairing-code usr_xxx       # コードは一度だけ表示
python3 client/public_api_admin.py create-key usr_xxx --scopes read,command,mcp
python3 client/public_api_admin.py users
python3 client/public_api_admin.py keys usr_xxx
python3 client/public_api_admin.py revoke-key key_xxx
python3 client/public_api_admin.py revoke-device dev_xxx
python3 client/public_api_admin.py disable-user usr_xxx       # --enable で戻す
python3 client/public_api_admin.py usage usr_xxx
```

利用者に渡すもの:ペアリングコード(期限15分が既定)とAPIキー。
どちらも発行時に一度だけ表示されます。再発行すれば古いものは無効になります。

## APIで直接

仕様は `openapi.json` の `/api/v1/admin/*` を見てください。

## デプロイ時の注意

- 中継サーバーのマスター合言葉は、Cloudflare Pages の環境変数
  `RELAY_SECRET` に設定してください(設定するとそちらが優先されます)。
- 利用者登録は管理者発行制です。誰でも登録できる形にはしていません
  (荒らし・総当たり対策)。公開登録が必要になったら、メール確認や
  招待制を足してください。
