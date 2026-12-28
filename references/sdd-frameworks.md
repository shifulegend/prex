# Adaptive SDD Framework Selection Guide

Select the Spec-Driven Development (SDD) framework that matches the project's scale, codebase age, and team structure.

## Framework Comparison

| Framework | Optimal Use Case | Unit of Work | Token Cost | Key Differentiator |
| :--- | :--- | :--- | :--- | :--- |
| **OpenSpec** | Brownfield modernization, iterative fixes, solo developers | The Change (Deltas) | Low | Minimal overhead; isolates proposed changes as requirement deltas without repo reorganization. |
| **GitHub Spec Kit** | Scaling teams, new features, balanced structure | The Feature | Medium | Phase-gated slash-command workflow (`/speckit.specify`, `/speckit.plan`, `/speckit.tasks`) with numbered feature isolation. |
| **BMAD Method** | Greenfield enterprise, regulated industries, complex scope | The Intent / Product | Very High | Multi-agent persona simulation (Analyst, PM, Architect, QA) with strict human-in-the-loop gates. |
| **AWS Kiro** | Deep AWS ecosystem integration | The Spec | Variable | Dedicated IDE generating EARS-based requirements, design, and tasks natively. |

## Selection & Migration Rules

- **Start Lean**: Solo or brownfield projects should default to **OpenSpec** to avoid bureaucratic bottlenecks.
- **Scale Up**: Transition to **GitHub Spec Kit** when multiple engineers or parallel agents work on concurrent features.
- **Enterprise / Regulated**: Reserve **BMAD** for high-compliance greenfield systems where auditability outweighs token cost and latency.
- **Portability**: Store all specs in plain Markdown (`specs/`) so artifacts remain tool-agnostic across framework transitions.

## Per-Framework Detail

### OpenSpec
- **Shape**: `openspec/specs/` holds current behaviour (source of truth); each proposed change gets a folder under `openspec/changes/` with a proposal, delta specs (ADDED / MODIFIED / REMOVED requirements), design notes, and tasks. Archiving a change merges its deltas into the specs and moves the folder to `changes/archive/`.
- **Workflow**: propose the change, review the artifacts, apply the tasks, then archive after it ships.
- **Pick it when**: the codebase already exists, changes are incremental, or one person wants the lightest process that still forces agreement before code.
- **Avoid it when**: the project needs heavyweight phase gates, multi-role review, or a full product definition before any feature work.
- **Source**: https://github.com/Fission-AI/OpenSpec

### GitHub Spec Kit
- **Shape**: a project constitution (principles every phase is checked against) plus per-feature specification, plan, and task artifacts, driven by ordered `/speckit.*` slash commands: constitution, specify, clarify, plan, checklist, tasks, analyze, implement.
- **Workflow**: specify the what and why first (no tech stack), then plan the how, break it into dependency-ordered tasks, analyze for cross-artifact consistency, then implement.
- **Pick it when**: a team or several parallel agents need the same phase gates and feature isolation, and the extra artifacts will actually be reviewed.
- **Avoid it when**: a solo developer is iterating quickly on an existing codebase; the ceremony costs more than it saves.
- **Source**: https://github.github.io/spec-kit/reference/agentic-sdd.html

### BMAD Method
- **Shape**: named specialist agents (analyst, product manager, architect, developer, UX) run facilitated workflows across four phases: analysis, planning, solutioning, implementation. Each phase produces documents that become context for the next; a quick-flow track exists for small, well-understood work.
- **Workflow**: product brief, then PRD and UX, then architecture and epics/stories with a readiness gate, then story-by-story implementation with review.
- **Pick it when**: the build is large, greenfield, or regulated, and auditability of decisions matters more than speed or token cost. State the high token cost to the user before recommending it.
- **Avoid it when**: the scope fits in one spec, the team is one person, or budget is tight.
- **Source**: https://docs.bmad-method.org/

### AWS Kiro
- **Shape**: an agentic IDE/CLI where each feature spec is three Markdown files under `.kiro/specs/<feature>/`: `requirements.md` (user stories with EARS acceptance criteria), `design.md` (architecture, data flow, error handling), and `tasks.md` (discrete tasks traced to requirements, grouped into dependency waves). Steering files under `.kiro/steering/` hold standing project context.
- **Workflow**: requirements-first (behaviour, then design, then tasks) or design-first (architecture, then derived requirements), with human approval between phases.
- **Pick it when**: the user already works in Kiro or is deep in the AWS ecosystem and wants the spec workflow built into the editor.
- **Avoid it when**: the user is committed to another agent/IDE; do not recommend switching editors just for specs, since the same artifacts work as plain Markdown anywhere.
- **Source**: https://kiro.dev/docs/specs/

## Recommendation Guardrails

- Recommend exactly one framework, in plain language, with the reason tied to the interview answers (codebase age, team size, compliance, budget). Offer the runner-up in one line.
- Frameworks change fast. Before naming exact commands, install steps, pricing, or version requirements, verify them against the official source above. If you cannot verify, say so and describe the workflow only. Do not invent commands, flags, file paths, or token-cost figures.
- Never let the framework choice block the interview: the constitution, EARS requirements, design, and tasks are plain Markdown and stay portable if the project switches frameworks later.
