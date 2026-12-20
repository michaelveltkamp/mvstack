---
name: no-comments
description: Remove explanatory comments from existing code or prevent them in new code. Use for comment cleanup across a project, directory, file, or diff, and whenever write-good-code runs. Preserve behavior and explain only verified external constraints.
---

# No comments

Make the code understandable with the comments hidden. Apply the same rule to comments you find and comments you are about to write.

## Set the scope

- Use the caller's scope and mode. For a project-wide cleanup, work through the project's source files in manageable batches. Skip generated and vendored code.
- Without an explicit target, use the current change, including staged, unstaged, and relevant new files. If there is no change, ask for a target.
- Apply cleanup by default. In review-only mode, suggest specific deletions or rewrites without editing. If asked to change only comments, flag any necessary code changes separately.
- Leave mandatory notices, required tool directives, and public API contracts intact. Strip redundant narration around them.

## Keep only explanations of external constraints

Keep or add a short explanation only when **both** conditions hold.

1. Something outside the project's control forces a surprising choice, such as a browser bug, a vendor limitation, or a protocol requirement.
2. The code can show the workaround but cannot convey why it is necessary.

Trace the affected path. Verify the constraint still applies to a supported version using a reproduction, upstream issue, or specification. A warning like `DO NOT REMOVE` or a ticket number alone proves nothing. If the constraint is gone, remove the explanation and flag any obsolete workaround separately. Remove unverified explanations and report unresolved risks. Leave the underlying behavior intact.

Name the affected platform, trigger, and failure. Link the issue when available. For example, this comment was useful while the project supported Firefox versions affected by [Mozilla bug 1282407](https://bugzilla.mozilla.org/show_bug.cgi?id=1282407).

```ts
link.click()
// Firefox before 50 can cancel the download if we revoke the URL immediately (Bug 1282407).
setTimeout(() => URL.revokeObjectURL(url), 0)
```

Mozilla fixed this in Firefox 50. If the project supports only newer versions, remove the comment.

## Replace everything else

- Delete narration, section banners, and commented-out code. Use the language's syntax to distinguish comments from strings and URLs.
- Name the value, unit, or decision behind an expression. Simplify the control flow or extract a cohesive operation when a comment narrates several steps. Avoid wrappers that merely repeat the next line.
- Turn an internal warning into a type, validation, guard, or regression test that enforces the rule. Keep changes local and preserve observable behavior.
- Trace lint and type suppressions to their cause. Fix the cause within scope and rerun the affected check with the rule enabled before dropping a suppression. Report any that remain necessary.

For example, make the retry policy readable at the call site.

```ts
// Allow another attempt after 30 seconds
if (now - last >= 30000) {
  retry()
}
```

```ts
const retryDelayMs = 30_000
const elapsedMs = nowMs - lastAttemptAtMs

if (elapsedMs >= retryDelayMs) {
  retry()
}
```

Test the boundary at 29,999 ms and 30,000 ms. A comment alone cannot catch an accidental change from `>=` to `>`.

## Check the result

Read the diff with comments hidden. Verify the rule is still clear, run the affected checks, and confirm the cleanup stayed in scope. Report any explanations kept and the evidence for each, plus any unresolved risks.
