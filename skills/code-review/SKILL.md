---
name: code-review
description: Review a pull request, diff or selected code for actionable correctness and regression risks. Trace affected callers, prioritize findings by impact and propose focused regression tests. Leave files unchanged.
---

# Code review

Help the author decide what to fix before merging. Work read-only. Do not edit files, post comments, approve or merge.

## Establish the change

- Read the request, repository guidance, acceptance criteria and relevant tests. Use the specified comparison. For a PR, inspect its merge-base diff against the target and the resulting files. For local work, include staged, unstaged and relevant untracked files. If nothing is identified, ask for a target.
- Distinguish a review of a change from a review of an existing module. In a diff, anchor findings to introduced or exposed behavior. Check the previous implementation before attributing a regression. Separate unrelated pre-existing issues.
- Follow each changed contract into its producers and consumers. Read past the diff. Check defaults, stored data, error handling and what callers do with a missing or delayed result.

## Try to disprove each concern

Pick the most consequential changed behavior. Find a reachable input, user action or ordering that would produce a wrong result. Trace it on both sides. Check whether validation, a type, transaction, cleanup or upstream guarantee already prevents it. Discard disproved concerns.

- For a new cache, compare two calls that should differ. Check the key, lifetime, invalidation and isolation between callers.
- For async work, reverse completion order, retry a failed operation or repeat a submission. Track which writes survive.
- For a changed boundary, check equality, zero, empty and missing values where valid. For a schema or API change, trace an older caller or stored record.
- Check accessibility and resource use when the diff touches a user interaction. Treat performance claims as hypotheses until supported by measurements or a bounded work count.

Use safe focused checks when available. Do not run destructive commands or untrusted scripts. Prefer the shortest public-API regression test that fails on the proposed change for the stated reason. Assert the visible outcome, including a second call or an unaffected control when needed. A missing test alone rarely warrants blocking a change.

## Report only actionable findings

Lead with findings, highest impact first. Combine symptoms with one cause. For each, include:

- **Impact and location** — a short title plus changed path and line or symbol. Block for reachable data loss, broken core flows or similarly severe consequences. Mark limited failures as non-blocking when there is a reasonable workaround.
- **Evidence** — the triggering example, expected and actual outcome, and why the change causes it. Say whether you reproduced it or traced the code.
- **Correction** — the smallest practical fix and a regression check that would catch the problem. Include a short proposed snippet when clearer than prose.

Keep uncertain assumptions under open questions. Skip preference-only feedback and speculative rewrites. Finish with coverage and checks you could not run. If nothing actionable remains, say so plainly and note any material gaps. Never invent an issue to fill a section.
