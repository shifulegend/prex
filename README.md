<div align="center">

# preX (`/prex`)

**Turn a plain-language interview into lean Spec-Driven Development contracts before writing a single line of code.**

[![License: MIT](https://img.shields.io/badge/License-MIT-059669.svg)](LICENSE) [![Claude Code Skill](https://img.shields.io/badge/Claude_Code-Skill-111827.svg)](SKILL.md) [![Agent Skills Standard](https://img.shields.io/badge/Agent-Skills-blue.svg)](SKILL.md) [![Requirements: EARS Syntax](https://img.shields.io/badge/Requirements-EARS_Syntax-7C3AED.svg)](references/ears-framework.md) [![Sponsor](https://img.shields.io/github/sponsors/shifulegend?label=Sponsor&logo=github&color=ea4aaa)](https://github.com/sponsors/shifulegend)


Works with Claude Code, Claude.ai, and Agent Skills-compatible coding agents.

</div>

---

## Why preX?

AI coding agents drift when dropped straight into code without boundaries. **preX** interviews you in plain, jargon-free language and produces a lean, versioned **Project Constitution**, **EARS-formatted requirements**, and **atomic tasks** gated behind Plan Mode.

```mermaid
flowchart TD
    A["/prex Interview"] --> B["SDD Framework<br/>(OpenSpec · Spec Kit · BMAD · Kiro)"]
    B --> C["Project Constitution<br/>(mission · tech-stack · roadmap)"]
    C --> D["Lean Agent Rules<br/>(CLAUDE.md < 50 lines)"]
    D --> E["Feature Spec Triad<br/>(EARS · design · tasks)"]
    E --> F["Plan-First Gate<br/>(/plan before coding)"]
```

![A /prex interview for a habit tracker: plain-language questions, then generated mission, tech-stack, roadmap, CLAUDE.md, and EARS requirements, ending at the Plan Mode gate](assets/demo.gif)

## Quickstart

Clone into your personal Claude Code skills directory and invoke `/prex`:

```bash
git clone https://github.com/shifulegend/prex.git ~/.claude/skills/prex
```

> [!TIP]
> To scope the skill to a single repository instead of installing globally (stripping `.git` so it doesn't create an embedded repository):
>
> ```bash
> git clone --depth 1 https://github.com/shifulegend/prex.git .claude/skills/prex && rm -rf .claude/skills/prex/.git
> ```

## What `/prex` Generates

| Artifact | Purpose | Key Guardrail |
| :--- | :--- | :--- |
| `specs/mission.md` | Product purpose, 3-5 personas, v1 scope, NFRs | Explicit in-scope / out-of-scope boundaries |
| `specs/tech-stack.md` | Pinned versions, DB schema, API contracts, CI/CD | Build-time estimate & security baseline |
| `specs/roadmap.md` | Chronological implementation phases | Keeps early code aligned with later phases |
| `CLAUDE.md` | Commands, coverage target, directory map, boundaries | Target < 50 lines to prevent instruction dilution |
| `requirements.md` | Unambiguous functional behavior | Written in EARS syntax mapped to tests |
| `design.md` | Data models, migrations, pagination, caching, JSDoc | Includes up/down SQL & rollback plan |
| `tasks.md` | Atomic sequential steps with lint/test gates | Hands off to read-only Plan Mode (`/plan`) before execution |

<details>
<summary><strong>Repository Structure &amp; Progressive Disclosure</strong></summary>

```text
prex/
├── SKILL.md
├── LICENSE
├── README.md
├── assets/
│   ├── demo.cast
│   └── demo.gif
├── evals/
│   └── evals.json
├── scripts/
│   └── run_evals.py
└── references/
    ├── ears-framework.md
    ├── sdd-frameworks.md
    └── canonical-templates.md
```

</details>

<details>
<summary><strong>Example Output (EARS Requirement &amp; Lean CLAUDE.md)</strong></summary>

```markdown
<!-- specs/features/auth/requirements.md -->
- WHEN a user submits invalid credentials 5 times within 15 minutes, THE auth service SHALL lock the account for 15 minutes and return HTTP 429.
- IF a JWT expires during an active session, THEN THE API middleware SHALL reject the request with HTTP 401 and log the event without exposing token contents.

<!-- CLAUDE.md (kept under 50 lines) -->
## Commands
- Test: `pnpm vitest run`
- Typecheck: `pnpm tsc --noEmit`

## Boundaries
- Never read or commit `.env*` files.
- Always run `/plan` before modifying `src/db/migrations/`.
```

</details>

> [!NOTE]
> `preX` never generates application code during `/prex` and hands off to read-only Plan Mode (`/plan`) before any implementation begins.

## Support preX

preX is free and MIT-licensed. Sponsorships fund the time to improve the `/prex` interview and its EARS spec templates, and to test it with Claude Code, Claude.ai and other Agent Skills-compatible coding agents.

- **Individuals:** [Sponsor on GitHub](https://github.com/sponsors/shifulegend) (monthly or one-time)
- **Teams & Companies:** Logo placement and maintenance sponsorship tiers are available on [GitHub Sponsors](https://github.com/sponsors/shifulegend).

## License

Distributed under the [MIT License](LICENSE).

## Related

`/prex` plans a new project: spec-driven development specs before code exists. For an existing repo, [claude-ready](https://github.com/shifulegend/claude-ready) audits it and sets up lean `CLAUDE.md`, scoped rules, permissions, and hooks. Plan with `/prex`, configure the agent with `/claude-ready`.
