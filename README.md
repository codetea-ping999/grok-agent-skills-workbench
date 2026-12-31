# Grok Agent Skills Workbench

**A documented selection of 18 agent-skill repositories, not a universal installer.**

[日本語](README.ja.md) · [Full catalog](docs/CATALOG.en.md) · [Review protocol](docs/REVIEW.md)

[Research & production supplement (5 references)](docs/RESEARCH_AND_PRODUCTION_SKILLS.md)

[Creative, UX and review supplement (7 new + 3 cross-references)](docs/CREATIVE_REVIEW_SKILLS.md)

This independent index separates four families of resources: research, software/product development, business operations, and AI/creative work. Each item has a fixed GitHub commit, source link, license evidence, service prerequisites and risk notes. The included offline planner selects a small, reviewable workflow without executing upstream code.

## Which Grok surface?

The word Grok covers different environments. A skill file being readable does not imply native plugin support or access to shell/MCP tools.

| Reviewed evidence | Repositories | Meaning |
|---|---|---|
| Grok Bot | Obsidian Skills, Last 30 Days | Upstream explicitly links Bot integration |
| Grok Build | Vercel Skills, Last 30 Days, Firecrawl, Railway Skills | Upstream explicitly documents Build support/installer |
| Grok chat beta | HyperFrames | Upstream advertises a beta chat connector; not established as Bot plugin |
| No explicit Grok route in reviewed sources | Other 12 repositories | Hold integration pending host-specific proof |

There are 6 distinct repositories with a documented Grok route; Last 30 Days appears in two columns. **Zero runtime integrations tested.** All 18 are indexed, including skills that may be useful for a different agent. Claims reflect only the pinned upstream references and do not establish ongoing availability, commercial eligibility, or account permissions.

```mermaid
flowchart TD
 A[Define one task] --> B[Select minimal skills]
 B --> C{Exact host documented?}
 C -->|No| D[Hold: verify host support]
 C -->|Yes| E[Inspect source and dependencies]
 E --> F[Review data, permissions and costs]
 F --> G[Isolated test with human approval]
 G --> H{Measured improvement?}
 H -->|No| I[Retain baseline]
 H -->|Yes| J[Consider deployment separately]
```

## Offline planner

Python 3.11+; standard library only. No agent credentials, network calls, installations or connector requests.

```sh
python3 workbench.py validate
python3 workbench.py list --host bot
python3 workbench.py list --category creative
python3 workbench.py show firecrawl
python3 workbench.py plan --profile public-research --host bot
python3 workbench.py plan --profile safe-automation --host build --add workspace-cli
python3 render_catalog.py --check
python3 -m unittest discover -s tests -v
```

The profile names are task proposals, not approved execution pipelines. The planner marks unsupported/undocumented routes **hold** and documented routes **review-before-any-use**. It never connects anything.

## Sources and limits

- [18 fixed upstream references and licensing metadata](sources.lock.json)
- [English catalog](docs/CATALOG.en.md) / [Japanese catalog](docs/CATALOG.ja.md)
- [Evaluation and security protocol](docs/REVIEW.md)

The MIT license applies only to this original workbench, not the linked upstream projects. Firecrawl's README declares AGPL-3.0 (repository SPDX not reported by GitHub); all links are references, no upstream source or SKILL.md body redistributed. Hosted services, assets and transitive dependencies may have separate terms. This is not affiliated with xAI.
