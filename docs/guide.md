# PhoneUse Public API 使い方ガイド(初心者向け)

自分のAndroidスマホを、プログラムやAIエージェントから操作できるAPIです。

## 全体の流れ

```
あなた ──APIキー──▶ 中継サーバー ──命令──▶ あなたのスマホ(PhoneUseアプリ)
あなた ◀──結果──── 中継サーバー ◀──結果── あなたのスマホ
```

スマホは自宅のWi-Fiでもモバイル回線でも大丈夫です。ポート開放は不要です。

## 1. 管理者からもらうもの

- **ペアリングコード**(`PU-XXXXXX-XXXXXX`):一度だけ使える、期限付きのコード
- **APIキー**(`puk_...`):プログラムから使う鍵。人に見せないでください

まだ無い場合は、運営者に「利用者登録とペアリングコードとAPIキーをください」と頼んでください。

## 2. スマホを接続する(ペアリング)

1. PhoneUseアプリをスマホに入れる
2. アプリの「設定」→「通信・更新」→「ペアリングコードで接続する」
3. コードを入力する。「接続しました。端末ID: dev_...」と出たら成功
4. その **端末ID(`dev_...`)** を控える
5. アプリで権限を許可し、「サーバー開始」を押す(画面は点けたままが確実)

## 3. APIを呼ぶ

```bash
export PHONEUSE_API_KEY=puk_...
export PHONEUSE_DEVICE_ID=dev_...

# 自分の端末一覧
curl -H "Authorization: Bearer $PHONEUSE_API_KEY" \
  https://phoneuse-relay.pages.dev/api/v1/me

# スマホの状態を聞く(結果まで待つ)
curl -X POST -H "Authorization: Bearer $PHONEUSE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"method":"GET","path":"/health"}' \
  https://phoneuse-relay.pages.dev/api/v1/devices/$PHONEUSE_DEVICE_ID/execute
```

Python / JavaScript のサンプルは `examples/` にあります。

## よく使う命令(path)

| path | method | 内容 |
|---|---|---|
| `/health` | GET | 状態確認(バッテリー等) |
| `/screen?compact=1` | GET | 今の画面の文字・要素 |
| `/screenshot?format=jpeg&scale=0.5` | GET | スクリーンショット |
| `/click_text` | POST | 文字で探してタップ `{"text":"設定"}` |
| `/tap` | POST | 座標タップ `{"x":500,"y":1000}` |
| `/type` | POST | 文字入力 `{"text":"こんにちは"}` |
| `/scroll` | POST | スクロール `{"direction":"down"}` |
| `/global` | POST | 戻る/ホーム `{"action":"back"}` |
| `/open_app` | POST | アプリ起動 `{"package":"com.android.settings"}` |
| `/notifications` | GET | 通知一覧 |
| `/apps` | GET | アプリ一覧 |
| `/usage` | GET | アプリ使用時間 |
| `/location` | GET | 現在地(許可時) |
| `/storage` | GET | ストレージ容量 |
| `/batch` | POST | 複数操作をまとめて実行 |

全機能は161種類あります。詳しくは仕様書 `openapi.json` と、MCPの `tools/list` を見てください。

## 権限(scope)

- `read`:読むだけ(GET)
- `command`:タップ・入力などの操作もできる
- `mcp`:MCP接続(Claude / ChatGPT / Gemini / DeepSeek DSH / Antigravity など)

## AIエージェントから使う(MCP)

MCP対応のAIには、このURLとAPIキーを登録します。

```
URL: https://phoneuse-relay.pages.dev/api/v1/mcp?device_id=dev_...
ヘッダー: Authorization: Bearer puk_...
```

## 安全の仕組み

- APIキーは利用者ごとに発行され、いつでも失効できます
- 自分の端末以外には命令できません(他人の端末は404)
- 「支払・購入・削除・送信」などのボタンは、`confirm: true` が無いと止まります
- パスワード欄には入力しません
- 利用上限(既定:60回/分、5000回/日)を超えると `429` が返ります
- 利用記録には命令の種類だけが残り、本文・結果・鍵は記録されません

## うまくいかないとき

- `401 unauthorized`:APIキーが違う/失効している
- `403 insufficient_scope`:権限不足(操作には `command` が必要)
- `404 device_not_found`:端末IDが違う、または他人の端末
- `409 device_busy`:前の命令が実行中。少し待つ
- `429 rate_limited`:上限超過。`Retry-After` 秒待つ
- 結果が来ない:スマホで「サーバー開始」が押されているか、画面が点いているか確認
