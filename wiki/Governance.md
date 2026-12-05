# Governance and Delivery Rules

## Ownership and attribution
- **Human Owner:** Abu Taher — DIAMOND RAJA.
- **AI collaborator:** DIAMOND KING.
- The AI collaborator does not become the repository owner and must not claim human authorship or authority.

## Work intake
Every substantive instruction must receive:
- A unique task ID.
- The originating prompt or issue reference.
- A concise scope and acceptance criteria.
- A list of affected repositories.
- A risk and permission assessment.
- A status and evidence record.

Do not turn every casual conversation into a code change. Record meaningful decisions, requirements, and delivery outcomes.

## Branch and pull request rules
1. Inspect repository instructions, current branch, open PRs, and relevant code before editing.
2. Avoid duplicate PRs and overlapping changes.
3. Create a focused feature branch from the current default branch.
4. Make the smallest coherent implementation that satisfies the task.
5. Add or update tests and documentation.
6. Run relevant checks and read the changed files back.
7. Open a PR with scope, evidence, limitations, and rollback notes.
8. Merge only when the exact diff, target branch, required checks, review requirements, and mergeability are verified.
9. Never bypass branch protection, required reviews, failed checks, or repository policy.
10. After merge, verify the target branch commit and record its SHA.

## Merge authorization
The Owner has authorized the AI collaborator to merge its own clearly scoped PRs when all applicable merge gates are satisfied. This is not permission to:
- Bypass required reviews or branch protection.
- Merge failing or unverified changes.
- Change unrelated code.
- Delete or archive repositories or files.
- Change repository visibility, secrets, account settings, billing, DNS, or production configuration without separate authorization.
- Publish or deploy to production without the required authorization.

If a required review or permission cannot be verified, leave the PR open and report the blocker.

## Evidence and honesty
Use PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED, and WAITING FOR OWNER precisely. Never claim a test, merge, deployment, or memory update without direct evidence.

A commit count or PR count is activity evidence, not proof of product capability. Product progress requires working behavior, tests, user value, and verified release evidence.

## Memory and audit
Maintain:
- A central append-only task ledger in the designated OS-AI repository.
- A local task record or reference in each affected repository.
- Cross-links between the central task ID, repository PRs, commits, checks, and release evidence.

Never store secrets or sensitive personal information in these records. Corrections should be appended; do not silently rewrite history.
