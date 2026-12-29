# 17CE 開発者ガイド

[English](README.md) · [简体中文](README.zh.md) · **日本語**

[組織プロフィール](../profile/README.ja.md) · [製品マニュアル](https://www.17ce.com/ja/doc/guide/overview.html) · [ヘルプセンター](https://www.17ce.com/ja/help) · [稼働状況](https://www.17ce.com/ja/status)

## 17CE Platform で初めて測定する

1. [サイト速度測定](https://www.17ce.com/ja)を開き、測定の許可を得たサイトの URL を入力します。地域または通信事業者を 2 つ選び、リクエストメソッドと IP バージョンをそろえます。
2. HTTP ステータスコード、名前解決で得た IP アドレス、接続時間、最初の 1 バイトを受信するまでの時間を比較します。特定の回線だけが遅い場合は、まず DNS の応答を比較し、次に Ping と経路追跡で通信経路を確認します。Ping が一度タイムアウトしただけでは、サイトが停止したとは判断できません。
3. 変化を追跡するには、[分散監視の手順](https://www.17ce.com/ja/doc/manual/distributed-monitoring.html)に沿って定期測定を設定します。異常が発生した日時、タイムゾーン、回線を記録してください。

ブラウザーからの測定にソフトウェアのインストールは不要です。ご自身のサーバーでプラットフォームから割り当てられた測定を実行する場合は、[17CE Probe の導入と運用](probe.ja.md)をご覧ください。

## アプリケーションと連携する

[API サービス](https://www.17ce.com/ja/api)の利用条件、アカウントの権限、利用上限、料金を確認してください。認証に必要なパラメーターは API ごとに異なります。

| 目的 | インターフェース | 初回の確認方法 |
| --- | --- | --- |
| アプリからエンドツーエンドの測定タスクを管理する | [タスク API v2](https://www.17ce.com/ja/doc/api) | 手順に沿ってログインフォームを送信し、JSON の `rt` が `1` であることを確認してから `data.token` を取得します。HTTP 200 だけではログインの成功を判断できません。 |
| ノードごとの結果を受信するたびに処理する | [WebSocket API とサンプル](https://www.17ce.com/ja/doc/api/websocket.html) | 認証後、自分のテストサイトを少数のノードから HTTP で測定します。`txnid` でイベントを関連付け、[パラメーターと結果の付録](https://www.17ce.com/ja/doc/api/appendix.html)で戻り値を確認します。 |

認証情報はサーバー側で管理します。認証に失敗した場合は、システム時刻、API バージョン、必須項目を確認してください。アカウント情報、トークン、署名、リクエストヘッダーの全文はログに残さないでください。

### CLI と SDK

WebSocket のドキュメントに Node.js、Python、HTML のサンプルがあります。CLI や特定の言語向け SDK をご希望の場合は、実行環境、想定する呼び出し方、機密情報を除いた出力例を添えて[機能を提案](https://github.com/17ce-com/.github/issues/new?template=feature_request_ja.yml)してください。公開済みのソースコードは[リポジトリ一覧](https://github.com/orgs/17ce-com/repositories)で確認できます。

## ドキュメントの改善に参加する

[開発環境と PR の作成](../CONTRIBUTING.ja.md) · [運用方針とリリース手順](maintainers.ja.md) · [脆弱性の報告](../SECURITY.ja.md)
