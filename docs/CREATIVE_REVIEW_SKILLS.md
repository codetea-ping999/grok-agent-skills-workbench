# Creative, UX and review skill supplement / 制作・UX・レビュー補足

Seven new review candidates plus three cross-references. The original 18-source planner and previous five-reference annex remain unchanged. Upstream runtime, install, rendering, account connections and model use were not performed. A link, license or supported installer does not establish actual execution on Grok.

元の18件＋前回5件の補足を保ったまま、新規7件を評価対象に追加し、重複3件は参照のみ。固定SHAとREADME・SKILL.mdパスを[一覧](../creative-review-skills.lock.json)に保存。

| Source | License | Upstream capability / 用途・限界 | Grok |
|---|---|---|---|
| [animation-engine](https://github.com/nocodehack/animation-engine/blob/6f317821e63c1afcaac873d3973aebe5cab3b87d/README.md) | [Apache-2.0](https://github.com/nocodehack/animation-engine/blob/6f317821e63c1afcaac873d3973aebe5cab3b87d/LICENSE) | Python + ModernGL vertical short animation; Python/GPU/FFmpeg, optional ElevenLabs voice API; installer changes agent skill dirs. Apache-2.0 plus NOTICE, Fredoka font OFL; independent asset/audio permissions.<br>Python＋ModernGL縦動画。GPU・FFmpeg・音声API等、導入で環境変更。素材・音声・フォント別権利。 | unconfirmed |
| [illustrate](https://github.com/boraiks/illustrate/blob/6f4b1f7e9afbd5b5cf56501f991988fad8874f07/README.md) | [MIT](https://github.com/boraiks/illustrate/blob/6f4b1f7e9afbd5b5cf56501f991988fad8874f07/LICENSE) | Interactive educational cutaway diagrams, Python 3, Chrome/Edge; upstream acknowledges approximate shapes, one small system per page, not engineering CAD. Bundled Three.js MIT, font OFL.<br>教育用の対話式断面図。形状は推定、厳密CADではない。Python3・ブラウザ。 | unconfirmed |
| [archlayers-skill](https://github.com/wei-yuming/archlayers-skill/blob/e3a67700c3daf80f87696ede53f27c3e2496ac2f/README.md) | [MIT](https://github.com/wei-yuming/archlayers-skill/blob/e3a67700c3daf80f87696ede53f27c3e2496ac2f/LICENSE) | Editable architecture drawings from JSON; Node 20+, Chrome/Chromium for PNG, fonts and npm dependencies; layout JSON authoritative, direct draw.io edits not synchronized back automatically.<br>JSONから編集可能な構成図。Node20＋、PNGはブラウザ。draw.io手修正は自動逆同期しない。 | unconfirmed |
| [iris](https://github.com/JLSteenwyk/iris/blob/893cf1bdb83708a56e788ed7a5b46e806cbc55fa/README.md) | [MIT](https://github.com/JLSteenwyk/iris/blob/893cf1bdb83708a56e788ed7a5b46e806cbc55fa/LICENSE) | Scientific plotting and visual QA; README lists Grok Build install only, discovery verified upstream for three other clients; Python >=3.12 demo and plotting dependencies. Style-memory feature needs user control.<br>科学可視化・レビュー。Grok Build導入記載のみ、実動未確認。Python3.12以上のデモ、描画依存、スタイル記憶。 | build-install-documented |
| [not-just-x](https://github.com/farrashaykar/not-just-x/blob/11db670249015d446b14d09750a1e2bc47a5e746/README.md) | [MIT](https://github.com/farrashaykar/not-just-x/blob/11db670249015d446b14d09750a1e2bc47a5e746/LICENSE) | Editing AI-style prose and preserving claims; Node >=20 CLI, plain Markdown alternative; Japanese beta, no evidence of native Grok integration. Not a detector guarantee.<br>文章の冗長さ・定型表現の修正、事実保持。日本語はβ、Node20またはMarkdown。 | unconfirmed |
| [better-microcopy](https://github.com/rileycx/better-microcopy/blob/f9b2acd00367720aee73ebc77cc2619f1fd75f0e/README.md) | [0BSD](https://github.com/rileycx/better-microcopy/blob/f9b2acd00367720aee73ebc77cc2619f1fd75f0e/LICENSE) | UI labels and error messages grounded in action semantics; Markdown, optional Python 3.9+ upstream offline benchmark. English tasks and model scoring do not prove human Japanese usability.<br>UI文言・実際の動作との整合。上流の英文モデル評価は日本語ユーザー評価ではない。 | unconfirmed |
| [skillblock](https://github.com/chen9965/skillblock/blob/58bbed975d1fc50819ddf9be045de63ab7d68cdb/README.md) | [MIT](https://github.com/chen9965/skillblock/blob/58bbed975d1fc50819ddf9be045de63ab7d68cdb/LICENSE) | Review evidence for unwanted promotion in skills; agent file access and Node >=20 companion, remote install requires Git. Cleanup/restore may modify files; no extra key does not imply no model costs.<br>スキル内の強制宣伝・紹介リンクのレビュー。Node20＋、リモート導入はGit。削除操作は変更を伴う。 | unconfirmed |

## Existing references / 重複参照

- [cinematic-scroll](https://github.com/Motionsites-AI/cinematic-scroll/tree/31a0f83770e50f689eb3f6c6cd28430b2f31a47f) — creative / motion reference; no second install entry.
- [walk-in-skill](https://github.com/Motionsites-AI/walk-in-skill/tree/3c0a01d89f0ec4271a84c0161820b5b84316f33b) — creative-coding-workbench.
- [viral-hook-launch](https://github.com/atharvamhaske/viral-hook-launch/tree/4c0f911eece3c30f50e7cc319107abd6c1c968b6) — ad-creative-workbench.

Motion/marketing skills are design references, not an invitation to generate or retrieve music, videos or proprietary pages. Do not duplicate dependency installs. Use only original or explicitly licensed assets and local mock pages. Motion should respect reduced-motion, mobile and keyboard operation; no unsolicited advertising or posting.

## Acceptance checks / 合格条件

Use synthetic local fixtures, a small bounded test, and an independent comparison with baseline. No execution is included in this review.

| Candidate | Proposed quality gate |
|---|---|
| animation-engine | Only silent own-shape fixture; no voice, music, remote service, installer or account changes. Verify frame count and movement with visual checks. |
| illustrate | Use harmless everyday objects; separate measured and estimated facts; no safety-critical technical advice or protected media. |
| archlayers-skill | Synthetic architecture only, compare each node and edge, preserve editable source and validate export, no internal topology/data. |
| iris | Use synthetic numerical data with exact axes/units/sample size and uncertainty; never invent findings or save user profile preferences without authorization. |
| not-just-x | Keep facts/citations, author voice and disclosure duties; no impersonation or evasion of academic/authorship rules. |
| better-microcopy | Test Japanese synthetic dialogs against actual handler semantics, destructive action scope, cost/refund and accessibility; no dark patterns. |
| skillblock | Read-only inspection on synthetic fixture; report exact file/line; preserve legitimate attribution and security controls. Not a security guarantee, malware scanner, or detection-evasion tool. Never delete/modify globally or install automatically. |

Iris's upstream explicitly lists Grok Build installation; its support matrix distinguishes installation and native discovery. Those are different from successful plotting on Grok; no local runtime validation. Other six explicit Grok paths were not confirmed in reviewed READMEs. Generic skills may be readable but not operational. All seven license grants apply to each project as identified; assets, dependencies, external accounts, data and example material can have separate conditions.

**推奨順**: 架空アーキテクチャ図解（ArchLayers）→日本語UI文言評価（better-microcopy）→合成データの科学図解（Iris）。SkillBlockは安全ツールの代替とせず、差し戻しの補助としてのみ利用検討。文章を整える際も根拠・帰属・開示義務を維持。
