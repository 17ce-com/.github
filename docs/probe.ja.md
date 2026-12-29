# 17CE Probe の導入と運用

[English](probe.md) · [简体中文](probe.zh.md) · **日本語**

17CE Probe はプラットフォームから割り当てられた測定を実行し、ネットワーク帯域を使用します。導入前にサーバーとネットワークの所有者から許可を得てください。サイトの速度を測るだけなら、[17CE Platform](https://www.17ce.com/ja) を直接利用できます。

## Docker で新しいノードを起動する

Docker を導入した Linux ホストで、`docker version` を実行して Docker デーモンに接続できることを確認します。以下は[公式ダウンロードページ](https://www.17ce.com/ja/download#probe-docker)の Probe v4 新規導入手順に沿った例です。

```sh
docker run -d --name 17ce-probe \
  --restart unless-stopped \
  -v 17ce-probe-state:/var/lib/17ce-probe \
  src.17ce.com/docker/probe:latest
docker ps --filter name=17ce-probe
docker logs --tail 50 17ce-probe
```

状態が `Up` のままで、再起動や接続失敗が繰り返されていないことをログで確認します。コンテナが終了した場合は `docker ps -a --filter name=17ce-probe` で終了ステータスを調べ、ログ、ホストのネットワーク、ボリュームの権限を確認します。ログを共有する前にノード識別子、アドレス、認証情報を取り除いてください。

## 停止・再開・アップグレード

- `docker stop 17ce-probe` で測定を停止し、`docker start 17ce-probe` で再開します。
- 更新前にイメージ ID と起動オプションを記録し、停止してからボリュームをバックアップします。ノードの識別情報を引き継ぐには、同じ `17ce-probe-state` を `/var/lib/17ce-probe` にマウントします。複数のインスタンスで同じ状態データを同時に使用しないでください。
- `latest` が指すイメージは変わります。環境を再現できるように検証済みイメージのダイジェストを記録し、切り戻し用に旧イメージとバックアップを保管します。再作成後はコンテナの状態とログを再確認します。

## Linux 用スクリプトと旧バージョンからの移行

systemd を使う x86_64 または ARM64 の Linux ホストでは、[公式インストールスクリプト](https://www.17ce.com/ja/download#probe)も利用できます。実行前に内容を確認してください。v3 のノードはバックアップを取り、ダウンロードページで自動移行の条件を確認します。複数インスタンス、コンテナ、独自構成の場合は個別に移行を計画してください。

[開発者ガイドに戻る](README.ja.md) · [導入時の問題を報告する](https://github.com/17ce-com/.github/issues/new?template=bug_report_ja.yml)
