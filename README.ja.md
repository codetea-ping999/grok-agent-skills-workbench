# Grok Agent Skills Workbench

**関連18リポジトリを用途別に選べる独立カタログ。全自動導入はしません。**

[English](README.md) · [日本語カタログ](docs/CATALOG.ja.md) · [導入評価・安全性](docs/REVIEW.md)

[研究・制作・就活の補足（5件）](docs/RESEARCH_AND_PRODUCTION_SKILLS.md)

[制作・UX・レビュー補足（新規7件＋重複3件参照）](docs/CREATIVE_REVIEW_SKILLS.md)

調査、開発・製品、業務運用、AI・クリエイティブの4分類に整理。上流READMEをコミットSHA単位で固定し、用途、ライセンス、必要なアカウント・料金・権限を記録しています。

## Grokで使えるか

「Grok Bot」と「Grok Build」、チャット接続は別の実行環境です。READMEを読めることと、プラグイン・MCP・ローカル処理を使えることは別です。

| 上流の記載 | 該当 | 評価 |
|---|---|---|
| Grok Bot | Obsidian Skills、Last 30 Days | 上流にBot接続案内あり |
| Grok Build | Vercel Skills、Last 30 Days、Firecrawl、Railway Skills | 上流にBuild対応案内あり |
| Grokチャット beta | HyperFrames | チャット接続記載のみ。Bot対応とは断定しない |
| 確認資料に明記なし | 残り12件 | Grok接続は保留、必要なら対応確認 |

延べ7経路、重複除いて6件。**18件の実行、認証、実機接続は未検証。** 公式対応を保証するものではありません。

## 使い方

Python 3.11以上、標準ライブラリのみ。ネット通信、設定変更、認証、導入は行いません。

```sh
python3 workbench.py validate
python3 workbench.py list --host bot
python3 workbench.py show firecrawl
python3 workbench.py plan --profile public-research --host bot
python3 workbench.py plan --profile local-media --host chat-beta
python3 render_catalog.py --check
python3 -m unittest discover -s tests -v
```

対応記載なしなら保留、対応記載ありでも「導入前レビュー」。既存環境を変更せず、選んだ1用途を安全なテスト環境で評価します。

- [全18件の固定SHA・ライセンス](sources.lock.json)
- [日本語用途別一覧](docs/CATALOG.ja.md)
- [評価基準・権限・費用のチェック](docs/REVIEW.md)

当リポジトリの自作コード・文書のみMITです。Firecrawl上流READMEはAGPL-3.0を明記（GitHubのSPDXは未検出）。各上流・素材・サービスのライセンスは別です。xAIとの提携・公式認定を示すものではありません。
