# EARS Framework Reference (Easy Approach to Requirements Syntax)

Use EARS to eliminate natural-language ambiguity in `requirements.md`. Every requirement must follow one of the five patterns below (or a valid combination) so requirements map directly to automated unit, integration, and state-machine tests.

## Core Patterns

| Pattern | Keyword Syntax | Architectural Purpose | Example |
| :--- | :--- | :--- | :--- |
| **Ubiquitous** | `The [system] shall [action]` | Always-active properties and core capabilities | `The system shall encrypt all PII at rest using AES-256.` |
| **Event-Driven** | `When [trigger], the [system] shall [action]` | Responses to discrete triggers or user inputs | `When the user submits valid credentials, the system shall issue a signed JWT.` |
| **State-Driven** | `While [state], the [system] shall [action]` | Behavior active only while a condition persists | `While offline, the system shall queue pending mutations locally.` |
| **Unwanted Behavior** | `If [condition], then the [system] shall [action]` | Error handling, fault tolerance, edge cases | `If the upstream API times out, then the system shall retry up to 3 times with exponential backoff.` |
| **Optional Feature** | `Where [feature], the [system] shall [action]` | Behavior conditional on feature flags or hardware | `Where SSO is enabled, the system shall redirect login requests to the configured IdP.` |

## Complex / Combined Requirements

Combine keywords when behavior depends on both a persistent state and a discrete trigger:
- `While [state], when [trigger], the [system] shall [action]`
- Example: `While the application is offline, when the user clicks Sync, the system shall display a queued-for-sync status banner.`

## Test Mapping Rules

- **Event-Driven** → Integration tests with explicit trigger inputs.
- **State-Driven** → State-machine / lifecycle tests.
- **Unwanted Behavior** → Boundary-condition and failure-injection unit tests.

## Generic Syntax and Ruleset

Every EARS requirement uses the same clause order:

> While <optional pre-condition>, when <optional trigger>, the <system name> shall <system response>

The ruleset: zero or many preconditions, zero or one trigger, exactly one named system, one or many system responses. Which clauses are present decides the pattern. Unwanted-behaviour requirements use `If <trigger>, then the <system> shall <response>` instead, so error handling reads differently from normal event handling.

## Writing Rules

- **Name the system** that responds (`the auth service`, `the habit tracker`), not a vague `the system`, when more than one component exists.
- **One behaviour per requirement.** If a sentence contains two independent responses, split it; each requirement must map to its own test.
- **Make the response measurable.** Numbers, status codes, and time bounds (`within 1 second`, `HTTP 429`) beat adjectives (`fast`, `secure`, `user-friendly`). If a limit came from the interview, use that exact limit.
- **Pick the narrowest pattern.** Use ubiquitous only for true invariants. If behaviour depends on a trigger or a state, say so with `When` or `While`.
- **Cover the unhappy path.** For every event-driven requirement that can fail (invalid input, timeout, permission denied), write the matching unwanted-behaviour requirement.
- **No implementation in requirements.** Database tables, libraries, and algorithms belong in `design.md`; requirements state observable behaviour only.
- **No invented limits.** If the user never gave a number, either ask or write the requirement without one. Do not fabricate thresholds to make a requirement look rigorous.

## Anti-Patterns

- `The system shall be fast and reliable.` (unmeasurable, two behaviours, no trigger)
- `When the user clicks save, the system shall save to Postgres and show a toast and send an email.` (implementation detail, three behaviours in one requirement)
- `The app should probably handle errors gracefully.` (no `shall`, no defined response)

## Full Test Mapping

- **Ubiquitous** → invariant/property tests and static checks (encryption at rest, headers present).
- **Event-Driven** → integration tests with explicit trigger inputs.
- **State-Driven** → state-machine / lifecycle tests (enter state, assert behaviour, exit state).
- **Unwanted Behavior** → boundary-condition and failure-injection unit tests.
- **Optional Feature** → tests run twice: feature flag on and off.
- **Complex** → combined state + trigger scenario tests.

## Source

EARS (Easy Approach to Requirements Syntax) was developed by Alistair Mavin and colleagues at Rolls-Royce and published at IEEE RE'09. Official guide: https://alistairmavin.com/ears/
