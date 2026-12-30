# Research and production skills / 研究・制作・就活の補足

Five complementary references. The original 18-item planner is unchanged: these are **review candidates**, not installed tools. See [fixed evidence](../research-production-skills.lock.json). No upstream runtime, credentials, model, rendering, or account was used.

元の18件の選択CLIはそのまま維持し、追加5件は候補別に評価する。Grokの各製品は同一ではない。「読める」ことと「実行可能」は別。ここでは上流文書とスキルファイルの存在を確認したのみ。

| Candidate | Purpose / 用途 | Grok evidence | License and practical limitation |
|---|---|---|---|
| [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/a8fa389fc7a5b92c9c65cb59401f3baa89ee60a0/README.md) | Research and independent review / 論文・実験レビュー | [Optional Grok MCP reviewer](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/a8fa389fc7a5b92c9c65cb59401f3baa89ee60a0/skills/shared-references/reviewer-backends.md); not Bot or Build installer | MIT; agents, search services, external compute and reviewer integrations may incur costs. AI review is no substitute for actual peer review. |
| [GEO SEO](https://github.com/zubair-trabzada/geo-seo-claude/blob/989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c/README.md) | Site analysis / 検索最適化の診断 | Claude Code CLI described; no explicit Grok route confirmed | MIT; Python dependencies, website access and possible PDF tooling; no measured ranking or citation lift. |
| [drawio-skill](https://github.com/Agents365-ai/drawio-skill/blob/a0f91f2bf809014d8fa6981454a268f857fdaf3c/README.md) | Architecture diagrams / 構成図作成 | Generic Agent Skills and optional MCP documented; explicit Grok route unconfirmed | [MITNC-1.0](https://github.com/Agents365-ai/drawio-skill/blob/a0f91f2bf809014d8fa6981454a268f857fdaf3c/LICENSE) is source-available with Anthropic-related exclusions; independent user conditions are defined separately; earlier v3.5.2 and earlier MIT scope per README. Do not treat current snapshot as OSI open source. Some exports require dependencies; diagram correctness needs independent checks. |
| [Remotion Skills](https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/README.md) | Programmatic video / 動画制作 | Grok Build explicitly listed; not Grok Bot | No repository license file confirmed in this snapshot; don't assume redistribution rights. Remotion runtime [commercial licensing](https://www.remotion.dev/docs/license) is separate; official skill describes organization-size conditions, account and checkout operations. Node/React/rendering dependencies, CPU/GPU/time and media rights vary. |
| [ASu Skills](https://github.com/Hisn00w/ASu-skills/blob/6317cace32d0dc63c5e785ab34a6415c6f47e65d/README.md) | Career preparation / 就活支援 | Codex, Claude Code and several other hosts listed; Grok not explicitly documented | MIT; installing CLI or browser integration changes local state; application workflows may send personal information externally. |

## Evaluation protocol / 評価ゲート

Start with a single, isolated fixture and an unmodified baseline. Inspect every dependency, license, destination and permission before a separately authorized installation; never infer execution support from an agent's ability to read a URL.

| Fixture | Acceptance / 合格条件 | Stop / 差し戻し |
|---|---|---|
| Research: one published public paper and a small synthetic dataset | Record reproducible command, seed, environment, actual result/provenance; validate each literature claim; independent reviewer evaluates the evidence. Bound trial to 15 minutes and two retries, no external spend by default. / 再現性、出典、実測値、時間・回数上限。 | Invented citation/measurement, indefinite GPU runs, data egress, spend or paper submission. / 捏造、無制限計算、外部送信、論文投稿。 |
| SEO: locally served mock website | Compare actual metadata and crawl policy with expected values; report diagnosis only. / 実装と診断の照合。 | Ranking guarantees, deceptive schema, fake endorsements, bulk spam, access-control evasion, unsolicited sales. / 順位保証、偽装、スパム、権限逸脱。 |
| Diagrams: small fictional service graph | Check every node/edge against source, preserve editable layout, verify export round-trip and label legibility. / ノード・接続・編集性と出力を照合。 | Incorrect relationships, secret values, real internal topology, unclear license. / 誤接続、機密、権利不明。 |
| Video: 3-second silent synthetic geometric composition | Check declared duration, frame count, resolution, playback and render budget, retain original files. / 長さ、フレーム数、解像度、再生、原本保持。 | Unlicensed footage/music/fonts, account/checkout changes, upload without approval. / 素材権利、購入、無断投稿。 |
| Job prep: fictional CV and invented public-role fixture | Every achievement is sourced to the given fixture; draft only, user reviews all claims. / 経歴の根拠と事実性、下書きのみ。 | Fabricated credentials, disclosure of real PII, impersonation, application or contact without consent. / 経歴捏造、個人情報漏えい、なりすまし・無断応募。 |

Run each scenario manually in a fresh sandbox only after explicit authorization. The supplement has **0 runtime-verified integrations**. No source code or skill instruction text is redistributed; linked licenses govern upstream works independently of this index.

優先順は、公開情報のみの論文監査 → 架空システム図解 → 無音動画の品質チェック。SEO・就活は外部送信を含まない模擬データで評価。導入判断には費用・権限・実測改善を別途記録する。リサーチ補助は研究成果や査読合格を保証しない。
