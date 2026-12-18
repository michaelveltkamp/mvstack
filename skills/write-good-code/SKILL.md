---
name: write-good-code
description: Use when implementing features, fixing bugs, refactoring, writing tests, or reviewing code in any language. Keep changes easy to understand and safe to modify by clarifying behavior, choosing simple designs, and verifying observable results.
---

# Write good code

Make it easy for the next engineer to find the rule, change it in one place, and prove the change works. Scale the work to the risk. A label change rarely needs a design discussion.

## Understand the change

1. Read the relevant repository instructions, the code being changed, a caller, and nearby tests. Follow local conventions for naming, dependencies, and tooling.
2. Identify the observable result and what must stay the same. Pick a concrete input and expected outcome. For a bug, reproduce the failure. For a refactor, capture existing behavior before changing it.
3. Find where the decision belongs. Trace a value from its source to its use. Fix the rule at its owner so every affected caller gets consistent behavior. Check for callers with different requirements.

## Choose the simplest design that works

- Name functions for what they do and values for what they represent. Include units where mistakes are plausible, such as `timeoutMs` or `priceInCents`.
- Keep related logic together. Use direct control flow and early returns when they make the normal path easier to follow. Extract a function when its name explains a meaningful decision or isolates a side effect.
- Ask whether two pieces of code must change together. Share a business rule when the answer is yes. Keep independent rules separate even if their implementations happen to match today.
- Add a dependency, abstraction, or configuration option only when you can name a current requirement it solves better than the existing tools. Avoid designing for hypothetical callers.
- Keep the diff focused. Preserve existing public contracts unless the task changes them. Update affected callers and documentation when a contract changes. Leave unrelated cleanup alone.
- Explain surprising constraints in comments, including why a workaround exists and when it can be removed.

### Sharing a confirmation dialog

If deleting a user and deleting a project share keyboard handling, focus management, and layout, reuse the dialog. Let each caller supply the copy and confirmation action. Keep project-specific permission checks and user-specific account cleanup with their respective features. If the shared dialog needs `isProject` to decide which API to call, move that decision back to the caller.

## Make mistakes hard to express

- Keep one source of truth. Derive values when possible. In React, compute a filtered list during render instead of synchronizing a second copy with an effect.
- Model mutually exclusive states explicitly. In TypeScript, use a discriminated union when different states require different data. If a refresh can fail while old data stays visible, represent that case too.
- Validate untrusted data where it enters the system. Narrow unknown values before use. Avoid unchecked casts, broad exception handlers, and suppressions that hide a broken assumption.
- Keep calculations predictable. Make network calls, persistence, and mutations explicit. A function named `calculateTotal` should leave the input order and stored cart untouched.
- Distinguish an empty result from a failed operation. Recover where the caller has enough context, or propagate the cause. Avoid exposing sensitive data in errors. Retry writes only when repeating them is safe.
- Consider timing when work overlaps. Check what happens if a request finishes late, a user submits twice, or a component unmounts.
- Choose algorithms appropriate for the expected input size. Measure a suspected bottleneck before introducing caching or memoization, then verify the improvement.

## Verify the behavior

1. Exercise the public behavior through the smallest useful test. Cover the requested outcome and the most consequential boundary or failure. For a bug, confirm the regression test fails for the original reason and passes after the fix when feasible.
2. Assert what a caller can observe. For a 20% discount on 10,000 cents, assert a total of 8,000 cents. Checking whether a helper ran would miss a rounding or arithmetic error. Verify a side effect directly when it is the contract, such as sending exactly one receipt.
3. Run focused tests first, then the relevant repository checks for the affected scope. If automated coverage is unavailable, exercise a concrete example and record the result. Never weaken a test to hide a failure.
4. Read the final diff from a caller's perspective. Can a valid input now fail? Can an error appear as success? Would changing the rule require editing several places? Remove accidental changes and fix problems introduced by the patch.
5. Report the behavior changed, checks actually run, and any remaining uncertainty. Distinguish observed results from assumptions.

For review-only requests, leave the code unchanged. Lead with concrete risks in order of impact. Give the location, triggering scenario, consequence, and smallest useful fix or test. Separate optional preferences from defects.
