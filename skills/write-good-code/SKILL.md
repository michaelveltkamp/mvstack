---
name: write-good-code
description: Use when implementing features, fixing bugs, refactoring, writing tests, or reviewing code in any language. Make code readable without explanatory comments, express constraints in code, and verify observable behavior.
---

# Write good code

Make it easy for the next engineer to find the rule, change it in one place, and prove the change works. Scale the work to the risk. A label change rarely needs a design discussion.

## Understand the change

1. Read the relevant repository instructions, the code being changed, a caller, and nearby tests. Follow local conventions for naming, dependencies, and tooling.
2. Identify the observable result and what must stay the same. Pick a concrete input and expected outcome. For a bug, reproduce the failure. For a refactor, capture existing behavior before changing it.
3. Find where the decision belongs. Trace a value from its source to its use. Fix the rule at its owner so every affected caller gets consistent behavior. Check for callers with different requirements.

## Choose the simplest design that works

- Name functions for what they do and values for what they represent. Include units where mistakes are plausible, such as `timeoutMs` or `priceInCents`.
- Ask whether two pieces of code must change together. Share a business rule when the answer is yes. Keep independent rules separate even if their implementations happen to match today.
- Add a dependency, abstraction, or configuration option only when you can name a current requirement it solves better than the existing tools. Avoid designing for hypothetical callers.
- Keep the diff focused. Preserve existing public contracts unless the task changes them. Update affected callers and documentation when a contract changes. Leave unrelated cleanup alone.

### Name the business decision

Read the call site first. Prefer a positive question like `qualifiesForFreeShipping(cart)` when the caller needs to know eligibility. Asking the reader to infer eligibility from `getShippingFee(cart) === 0` hides the rule behind its consequence.

Keep each function at one level of detail. Give a calculation its own name when it introduces useful vocabulary. Prefer an explicit early return when it makes a branch easier to follow. Keep a simple expression inline when extracting it would only add another jump.

```ts
type Cart = { subtotalCents: number, discountCents: number }

const FREE_SHIPPING_THRESHOLD_CENTS = 5_000
const SHIPPING_FEE_CENTS = 499

function getDiscountedSubtotal(cart: Cart) {
  return cart.subtotalCents - cart.discountCents
}

function qualifiesForFreeShipping(cart: Cart) {
  return getDiscountedSubtotal(cart) >= FREE_SHIPPING_THRESHOLD_CENTS
}

function getShippingFee(cart: Cart) {
  if (qualifiesForFreeShipping(cart)) {
    return 0
  }

  return SHIPPING_FEE_CENTS
}
```

Use the same eligibility check for the cart banner and checkout. Test both outcomes when a discount brings the subtotal to exactly €50 and to one cent below it.

### Sharing a confirmation dialog

If deleting a user and deleting a project share keyboard handling, focus management, and layout, reuse the dialog. Let each caller supply the copy and confirmation action. Keep project-specific permission checks and user-specific account cleanup with their respective features. If the shared dialog needs `isProject` to decide which API to call, move that decision back to the caller.

## Make the code explain itself

Default to no explanatory comments. When you feel the need to write one, pause and ask what the reader would struggle to infer. Fix that part of the code first.

- If the comment translates an expression, name the value, unit, or decision. If it narrates steps, simplify the control flow or extract a cohesive operation. Avoid wrappers that merely repeat the next line.
- If it warns that something must always be true, enforce the rule with a type, validation, or a guard at the boundary. Add a regression test for the failure the warning describes.
- If it justifies a workaround or suppresses a lint or type error, trace the underlying problem. Fix the cause within scope. When removing a suppression, rerun the affected check with the rule enabled.
- In code you change, remove redundant narration, section banners, and commented-out code. Leave unrelated files alone.

For example, make the retry policy readable at the call site.

```ts
// Allow another attempt after 30 seconds
if (now - last >= 30000) retry()
```

```ts
const retryDelayMs = 30_000
const elapsedMs = nowMs - lastAttemptAtMs
if (elapsedMs >= retryDelayMs) retry()
```

Test the boundary at 29,999 ms and 30,000 ms. A comment alone cannot catch an accidental change from `>=` to `>`.

Preserve license notices, required tool directives, and public API contracts. Keep a brief rationale only for a verified external constraint the code cannot express, such as a vendor bug. Cite the relevant issue or specification when available. If an existing warning is unclear, investigate before deleting it. Flag unresolved risks instead of guessing.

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
4. Read the changed code with comments hidden. Can you understand the decision at the call site before opening its implementation? Rewrite unclear logic, then check the remaining comments in the diff against the exceptions above.
5. Read the final diff from a caller's perspective. Can a valid input now fail? Can an error appear as success? Would changing the rule require editing several places? Remove accidental changes and fix problems introduced by the patch.
6. Report the behavior changed, checks actually run, and any remaining uncertainty. Distinguish observed results from assumptions.

For review-only requests, leave the code unchanged. Lead with concrete risks in order of impact. Give the location, triggering scenario, consequence, and smallest useful fix or test. Separate optional preferences from defects.
