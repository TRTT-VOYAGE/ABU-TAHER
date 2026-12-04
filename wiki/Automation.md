# One-Prompt / Multi-Repository Automation

## Goal
A single authorized instruction should create one traceable task and coordinate work across the relevant repositories. The system should reduce forgotten work without copying unrelated code or granting unrestricted access.

## Proposed event flow
1. **Intake:** A command is submitted to the designated OS-AI control surface (for example, an issue/comment with an agreed command format).
2. **Normalize:** The intake workflow creates a unique task ID, records the request, scope, acceptance criteria, risk level, and originating repository.
3. **Route:** A version-controlled registry maps the task to the repositories that are actually affected.
4. **Dispatch:** The central coordinator sends an authenticated repository_dispatch event to each selected repository using a narrowly scoped GitHub App installation token or equivalent approved credential.
5. **Local execution:** Each receiving repository validates the task, checks its own instructions, creates a feature branch, performs only its assigned work, runs local checks, and opens a PR.
6. **Collect:** Each repository reports its PR URL, branch, commit SHA, checks, and blockers to the central task ledger.
7. **Review and merge:** The merge gate evaluates each PR independently. No repository may be merged merely because another repository passed.
8. **Close the task:** The central ledger records final status per repository and links the verified merged commit or unresolved blocker.

## Work in any repository
When work starts in a child repository, that repository should emit a task event to the central coordinator. The coordinator records the work centrally and routes only required policy or follow-up changes. It must not replicate the same source-code diff to all repositories.

## Policy propagation
- Keep the canonical policy version in the OS-AI repository.
- Give every policy release a version, changelog entry, effective date, and compatibility notes.
- Each participating repository receives a policy-update PR or a versioned policy reference.
- Validate the policy version and local acknowledgement in CI.
- Record policy_version, task_id, and repository identity in task evidence.
- Do not silently overwrite local repository-specific instructions. Resolve conflicts explicitly and preserve stricter security controls.

## Security requirements
- Prefer a GitHub App with only the required repository permissions and selected repository installation.
- Do not use a personal access token with broad organization-wide permissions when a narrower app token can do the job.
- Do not put credentials in prompts, source files, Wiki pages, logs, or generated artifacts.
- Validate the dispatch payload and allowlisted repository identity.
- Use idempotency keys to prevent duplicate execution.
- Add rate limits, retries with backoff, dead-letter/error reporting, and an audit log.
- Treat external issue/comment content as untrusted input. Never execute arbitrary shell commands from a prompt.

## Important limits
A Wiki page alone does not install workflows, grant repository permissions, create tokens, or run background agents. Every participating repository must have a compatible receiver workflow and explicit authorization. A task may affect fewer than nine repositories when only a subset is relevant.

## Rollout stages
1. Document the contract and registry.
2. Implement the central intake and task ledger.
3. Pilot dispatch to one low-risk repository.
4. Add local receiver workflows and tests.
5. Expand to the nine approved repositories after their exact identities and permissions are verified.
6. Add policy version checks, retry handling, and operational monitoring.
7. Verify end-to-end execution with a harmless test task before enabling real changes.
