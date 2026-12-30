# Review protocol / 導入評価と権限

## Verification boundary

We retrieved repository metadata and the README at each default-branch commit. Vercel's pinned agent support document explicitly identifies Grok Build. The recorded route labels summarize what upstream says, not a tested or guaranteed connector. No upstream code, install script, model, account or connector was executed or configured here. The commit is a document anchor, not evidence of a signed release artifact or audited transitive dependencies.

## Before enabling one tool

1. Specify the exact host: Bot, Build or beta chat connector. If the route is not documented, hold. Do not imply cross-host interoperability from a skill format.
2. Review source at the fixed commit, individual skill instructions, manifests, dependencies, package identity/hash, license, telemetry and credentials. Treat external prompts and instructions as untrusted input.
3. Identify specific actions, data, outbound network, cost and access permissions. Use a dummy account/workspace and synthetic or public data. Do not provide secrets to a prompt or check them into Git.
4. Set a strict task and time budget, collect sanitized evidence, and compare a baseline before/after. Do not install every candidate or turn on a broad tool permission mode.
5. Confirm explicitly before live changes, deployment, uploads, paid resources, customer communication or other external side effects. Local storage is not proof of local inference.
6. Keep only the components that improve measured correctness, speed, or human effort; verify complete rollback.

## Evaluation tasks

| Test | Baseline / candidate | Acceptance |
|---|---|---|
| Public research | Fixed topic over fixed time range | Source dates and citations accurate; no account access or unknown data leak; time saved |
| Product & development | One synthetic PRD or fixture bug | Accepted criteria met; regression tests pass; manual corrections reduced; no auto-push |
| Workspace & operations | Dummy document/workflow or sandbox project | Read-only results and exact scope; no trigger, mail, live deploy, database or store mutation |
| Media & interface | Original 2-second silent HTML animation, synthetic UI sample | Actual frame count/output, visual inspection and repeatability; no external footage upload |
| AI research | One local synthetic evaluation | Reproducible input/output and pinned environment; report runtime and cost; no uncontrolled model downloads |
| Finance education | Timestamped public or synthetic sample dataset | Distinguish analysis vs execution; no brokerage account, orders, investment advice or automated trades |

## Sensitive integrations

- Last 30 Days may access authenticated sources and optional paid APIs; verify each source independently, date filters and lawful access. Never bypass install confirmation. Firecrawl Build OAuth is separate from its CLI/API-key route; use public allowed targets and a budget.
- The Obsidian plugin may access notes; use synthetic notebooks and isolate permissions. Vercel Skills and gstack document telemetry. Shopify README describes default-on telemetry and store execution; disable telemetry for a private trial, inspect settings and scopes.
- Google Workspace OAuth, Shopify stores, Neon databases, n8n workflows and Railway deployment are high-impact. Do not expose customer or personal data, live credentials, production databases, or cloud resources; approval of a catalog is not approval of those actions.
- Finance skills are scoped to learning and research. Do not submit or automate financial orders. Human judgment and independent verification still apply.
- Deepgram and HyperFrames can process media through hosted services; do not upload personal voice, footage or other sensitive files without authority. Use original licensed material. HyperFrames local CLI and hosted connectors are different paths.
- AGPL and other upstream/component license obligations remain with those projects; verify actual license before use or modification. No upstream content is bundled here.

## Update and rollback

Update a source only after checking its exact reviewed commit and license evidence; regenerate the catalogs and rerun tests. Do not auto-install, update or deploy upstream code. For an authorized separate integration trial, take a backup of trial-specific settings and confirm only trial-specific changes, credentials and processes are removed. Never modify an existing personal agent profile to run this planner.
