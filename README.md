# agent-skills

Platform-agnostic **agent skills** monorepo maintained by [Patrick Diamitani](https://github.com/diamitani).

Canonical source of truth: `skills/<slug>/SKILL.md` (YAML frontmatter with `name` + `description`, then the recipe body). Optional per-skill `README.md` or `template.json`.

Generated packs live under `dist/<platform>/<slug>/` and are produced by `scripts/build.py`. Do not hand-edit `dist/`.

## Skills

| Slug | Name | Description |
|------|------|-------------|
| [build-loop](skills/build-loop/) | build-loop | Prompt, PAL intent, POP documents, agent, check and fix (3 tries, then hold); every edit goes back through PAL. |
| [project-board-organizer](skills/project-board-organizer/) | project-board-organizer | Audit and clean messy project boards (Asana, ClickUp, Monday, Trello, Notion, Jira): rewrite tasks for an audience, reorganize sections, preview before apply. |
| [social-media-cleanup](skills/social-media-cleanup/) | Social media cleanup | Audit public social content; review findings and remove approved items only. |
| [typesafe-ai](skills/typesafe-ai/) | typesafe-ai | Build typed AI judgments with evidence, thresholds, and uncertainty handling. |
| [prospect-automation](skills/prospect-automation/) | prospect-automation | Signal/ICP and uploaded-list research with evidence-backed SURE/Review/Rejected exports; drafts only. |
| [sales-account-research](skills/sales-account-research/) | sales-account-research | Research a prospect or account for needs, stakeholders, and fit before contact. |
| [sales-crm-update-proposals](skills/sales-crm-update-proposals/) | sales-crm-update-proposals | Propose traceable CRM updates from calls, emails, and meetings; writes need approval. |
| [sales-daily-cro-report](skills/sales-daily-cro-report/) | sales-daily-cro-report | Prepare the daily sales report for the owner or chief revenue officer. |
| [sales-discovery-and-qualification](skills/sales-discovery-and-qualification/) | sales-discovery-and-qualification | Review discovery notes or plan questions to decide whether an opportunity is qualified. |
| [sales-expansion-and-churn-signals](skills/sales-expansion-and-churn-signals/) | sales-expansion-and-churn-signals | Review customers for growth opportunities, renewal risk, or declining engagement. |
| [sales-follow-up-and-nurture](skills/sales-follow-up-and-nurture/) | sales-follow-up-and-nurture | Decide who needs a follow-up and draft the next message. |
| [sales-icp-definition](skills/sales-icp-definition/) | sales-icp-definition | Define target segments and refresh an ideal customer profile before prospecting. |
| [sales-inbound-lead-triage](skills/sales-inbound-lead-triage/) | sales-inbound-lead-triage | Assess, route, and draft a reply for a new inbound inquiry or demo request. |
| [sales-label-venue-partnerships](skills/sales-label-venue-partnerships/) | sales-label-venue-partnerships | Identify and develop partnerships with labels, venues, promoters, and similar organizations. |
| [sales-lead-scoring](skills/sales-lead-scoring/) | sales-lead-scoring | Rank leads or accounts by fit and buying intent. |
| [sales-meeting-preparation](skills/sales-meeting-preparation/) | sales-meeting-preparation | Prepare a brief for a scheduled sales call, discovery meeting, or demo. |
| [sales-objection-and-competitive-response](skills/sales-objection-and-competitive-response/) | sales-objection-and-competitive-response | Draft a factual response to price, timing, trust, fit, or competitor concerns. |
| [sales-outbound-sequence-planning](skills/sales-outbound-sequence-planning/) | sales-outbound-sequence-planning | Plan a multi-touch outbound sequence across approved channels. |
| [sales-personalized-outreach-drafting](skills/sales-personalized-outreach-drafting/) | sales-personalized-outreach-drafting | Draft a first-touch sales message from verified prospect research. |
| [sales-pipeline-and-forecast-review](skills/sales-pipeline-and-forecast-review/) | sales-pipeline-and-forecast-review | Review open opportunities, pipeline health, and a revenue forecast. |
| [sales-proposal-and-sow-drafting](skills/sales-proposal-and-sow-drafting/) | sales-proposal-and-sow-drafting | Draft a proposal, quote, or statement of work for a qualified opportunity. |
| [sales-prospect-list-hygiene](skills/sales-prospect-list-hygiene/) | sales-prospect-list-hygiene | Clean a prospect list, remove duplicates, and apply suppression rules. |
| [sales-signal-based-prospecting](skills/sales-signal-based-prospecting/) | sales-signal-based-prospecting | Find timely public buying signals that justify contacting a prospect. |
| [sales-social-dm-drafting](skills/sales-social-dm-drafting/) | sales-social-dm-drafting | Draft a short professional direct message for a social platform. |
| [sales-trial-to-paid-conversion](skills/sales-trial-to-paid-conversion/) | sales-trial-to-paid-conversion | Help free or trial users decide whether to upgrade to a paid plan. |

## Platforms (`dist/`)

| Platform | Output | Mapping notes |
|----------|--------|---------------|
| **grokbot** | `SKILL.md` | Prefer Grok Bot / Cursor **connectors**; `/workspace` snapshots. |
| **claude** | `SKILL.md` (kebab-case `name`) | Claude Code / Agent Skills frontmatter; MCP or `skill-asana-organizer` bash connectors + env tokens. |
| **openai** | `AGENTS.md` + `instructions.md` (≤8000 chars) | Custom GPT / Agents: prefer Actions/MCP over pasting tokens. |
| **cursor** | `.mdc` rule file | Cursor rules-style frontmatter; MCP connectors first. |
| **codex** | `AGENTS.md` | Codex agent instructions; MCP or repo connector scripts. |
| **gemini** | `GEMINI.md` | Gemini extensions/tools when present; copy-ready plans if writes unavailable. |

Tool-specific lines that differ by target are appended as a **Platform notes** section (connectors vs API tokens, where snapshots live, chat-only fallbacks).

## How to add a skill

1. Create `skills/<slug>/SKILL.md` with `name` and `description` frontmatter, then the body.
2. Optionally add `skills/<slug>/README.md` and `skills/<slug>/template.json`.
3. Run locally:
   ```bash
   python3 scripts/validate.py
   python3 scripts/build.py
   ```
4. Commit `skills/`, `index.json`, and regenerated `dist/`. Open a PR.

## CI

CI workflow is prepared but not installed: the current GitHub token lacks `workflow` scope and the workflow push failed. Until it can be installed, run `validate.py` and `build.py` locally before pushing.

## Upstream

`project-board-organizer` v2 is upgraded from [skill-asana-organizer](https://github.com/diamitani/skill-asana-organizer) (Claude Code skill, bash connectors, MCP server). That repo stays the Claude/script home; this monorepo is the multi-platform skill source.

## License

MIT © Patrick Diamitani, 2026
