# 17CE プロジェクトへの参加方法

[English](https://github.com/17ce-com/.github/blob/master/CONTRIBUTING.md) · [简体中文](https://github.com/17ce-com/.github/blob/master/CONTRIBUTING.zh.md) · **日本語**

ドキュメントの訂正、導入例の追加、回帰テストの作成など、さまざまな形で参加できます。対象リポジトリの README とライセンスを確認し、[行動規範](https://github.com/17ce-com/.github/blob/master/CODE_OF_CONDUCT.ja.md)を守ってください。

## 問い合わせ先を選ぶ

- **不具合報告・機能提案**　対象プロジェクトの既存の Issue を検索してください。公開リポジトリがない場合は、製品名を添えて[組織の窓口](https://github.com/17ce-com/.github/issues/new/choose)から送信できます。
- **アカウント・利用上限・請求**　[ヘルプセンター](https://www.17ce.com/ja/help)または公式サイトのサポート窓口をご利用ください。アカウント情報を公開しないでください。
- **脆弱性**　[セキュリティポリシー](https://github.com/17ce-com/.github/blob/master/SECURITY.ja.md)に沿って非公開で報告してください。

ネットワークの問題を報告する際は、測定の種類、地域、通信事業者、日時、タイムゾーンを記載します。Cookie、鍵、ノード識別子、内部アドレス、個人情報は削除してください。検証は許可を得た対象に限ります。

## 変更を提案する

1. 軽微な文書の訂正は直接 PR を作成できます。API の変更、依存パッケージの追加、導入方法の変更は、先に Issue で影響と互換性について相談してください。
2. 対象リポジトリをフォークし、最新のデフォルトブランチから `git switch -c docs/probe-install` などで作業ブランチを作成します。README に沿って環境を準備し、ローカルのテストデータを使います。
3. 1 件の PR では 1 つの課題を扱います。不具合を修正したら回帰テストを追加し、関連する説明やサンプルも更新します。書式チェック、テスト、`git diff --check` を実行してください。
4. 関連ファイルだけをコミットして自分のブランチにプッシュし、元のリポジトリのデフォルトブランチに向けて PR を作成します。目的、影響、関連 Issue、確認手順と結果、必要に応じて切り戻し方法を記載します。
5. レビューや CI の結果に応じて同じブランチを修正します。マージ前に CI の成功を確認し、検証できなかった点を明記します。

## 初めて組織のドキュメントを編集する

プローブの導入手順を更新する例です。[17ce-com/.github](https://github.com/17ce-com/.github) をフォークし、`YOUR-ACCOUNT` を自分の GitHub ユーザー名に置き換えてください。

```sh
git clone https://github.com/YOUR-ACCOUNT/.github.git 17ce-community
cd 17ce-community
git switch -c docs/probe-install
```

[ローカル環境の準備](https://github.com/17ce-com/.github/blob/master/README.ja.md)に沿って依存パッケージをインストールします。`docs/probe.ja.md` と対応する英語版・中国語版を更新し、Markdown のプレビューとコマンドの出典を確認してから検査を実行します。

```sh
sh check.sh
git add docs/probe.md docs/probe.zh.md docs/probe.ja.md
git diff --cached --check
git diff --cached
git commit -m "docs: プローブの導入手順を更新"
git push -u origin docs/probe-install
```

組織プロフィールや共通テンプレートには、他のリポジトリでも開ける絶対 URL を使います。変更の影響範囲は[メンテナーガイド](https://github.com/17ce-com/.github/blob/master/docs/maintainers.ja.md)で確認してください。
