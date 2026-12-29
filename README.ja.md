# 17CE · GitHub コミュニティと開発者向けドキュメント

[English](README.md) · [简体中文](README.zh.md) · **日本語**

このリポジトリでは、[17CE の組織プロフィール](profile/README.ja.md)、開発者向けドキュメント、組織共通のコミュニティファイルを管理しています。サイトの速度測定、プローブの導入、API 連携については、[開発者ガイド](docs/README.ja.md)をご覧ください。

[公式サイト](https://www.17ce.com/ja) · [公式ブログ（中国語）](https://blog.17ce.com/) · [公開リポジトリ](https://github.com/orgs/17ce-com/repositories) · [フィードバック](https://github.com/17ce-com/.github/issues/new/choose)

## 変更するファイルを探す

| 作業 | ファイル |
| --- | --- |
| 組織の紹介、ロゴ、プロジェクト一覧の更新 | [組織プロフィール](profile/README.ja.md) |
| 連携例や導入手順の追加 | [開発者ガイド](docs/README.ja.md) · [プローブの導入](docs/probe.ja.md) |
| リポジトリの運用方針、CI、リリース手順の管理 | [メンテナーガイド](docs/maintainers.ja.md) · [GitHub Actions](.github/workflows/ci.yml) |
| コミュニティのルールの更新 | [参加方法](CONTRIBUTING.ja.md) · [行動規範](CODE_OF_CONDUCT.ja.md) · [セキュリティポリシー](SECURITY.ja.md) |
| フォームやレビュー項目の編集 | [不具合報告](.github/ISSUE_TEMPLATE/bug_report_ja.yml) · [機能提案](.github/ISSUE_TEMPLATE/feature_request_ja.yml) · [問い合わせ先](.github/ISSUE_TEMPLATE/config.yml) · [PR テンプレート](.github/PULL_REQUEST_TEMPLATE.md) |

## ローカルでの確認

Git と Python 3.13 を用意し、macOS または Linux でリポジトリのルートから以下のコマンドを実行します。初回は必要なパッケージをダウンロードします。

```sh
python3.13 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
sh check.sh
```

Python のコードスタイル、GitHub Actions と Issue フォームの形式、内部リンク、言語切り替え、組織プロフィールのリンクを検査します。Markdown はライトテーマとダークテーマの両方でプレビューし、外部リンクを変更した場合は実際に開いて確認してください。

## 適用範囲とライセンス

GitHub は公開リポジトリ `17ce-com/.github` のデフォルトブランチから、組織プロフィールと共通ファイルを読み込みます。各リポジトリで共通ファイルを上書きできます。README、ライセンス、ワークフローは各プロジェクトで管理します。詳しくは[メンテナーガイド](docs/maintainers.ja.md)をご覧ください。

[MIT ライセンス](LICENSE)は、このリポジトリで作成した文書、テンプレート、検査スクリプトに適用されます。他のリポジトリ、リンク先のコンテンツ、ブランドのロゴ、紹介している製品は対象外です。
