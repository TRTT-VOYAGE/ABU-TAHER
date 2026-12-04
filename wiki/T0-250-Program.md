# T-0 / 250 Program

## Program baseline
- Program counter: **T-0**
- Target: **250**
- Scope: governed, evidence-backed work toward the nine-product DR-DK ecosystem.
- Start date: 2026-12-04.

The counter is a program sequence, not a claim that 250 tasks have been completed. Increment only when a distinct, substantive task has a traceable scope and evidence record. Do not increment for empty commits, duplicate prompts, cosmetic-only activity, or unverified claims.

## Definition of a qualifying task
A task qualifies when it has:
1. A unique task ID and clear acceptance criteria.
2. A meaningful product, engineering, security, documentation, or governance outcome.
3. A repository branch/PR or an explicitly recorded reason no code change was appropriate.
4. Relevant checks or a clear NOT TESTED statement.
5. Read-back evidence and a final status.
6. A central ledger entry and local repository reference where applicable.

## Task states
PLANNED → IN_PROGRESS → VALIDATING → PR_OPEN → MERGED → VERIFIED

Alternative states: BLOCKED, WAITING_FOR_OWNER, NOT_TESTED, FAILED, CANCELLED.

## Program dashboard fields
| Field | Meaning |
|---|---|
| Task ID | Stable identifier, e.g. T-0001 |
| Trigger | User's trigger label, e.g. T-0 |
| Goal | Intended outcome |
| Repositories | Exact repositories affected |
| PRs | One PR link per repository |
| Checks | Workflow/test results |
| Merge SHA | Verified merge commit per repository |
| Product evidence | Working behavior and user value |
| Blockers | Permissions, reviews, tests, or dependencies |
| Final status | Verified task state |

## Anti-gaming rule
Do not optimize for commit counts, PR counts, changed-line totals, or contribution graph appearance. The objective is durable working software and useful products.
