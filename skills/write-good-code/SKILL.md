---
name: write-good-code
description: Use when implementing features, fixing bugs, refactoring, writing tests, or reviewing code in any language. Make code readable without explanatory comments, express constraints in code, and verify observable behavior.
---

# Write good code

Make it easy for the next engineer to find the rule, change it in one place, and prove the change works. Scale the work to the risk. A label change rarely needs a design discussion.

On every invocation, load and apply [`no-comments`](../no-comments/SKILL.md) before writing or reviewing code. Use the sibling file or invoke `$no-comments` by name. Pass the same task scope and mode. Limit cleanup to the code this task changes. If neither source is available, tell the user the skill is missing.

For review-only requests, run `no-comments` in review-only mode and leave files unchanged. Report concrete risks in order of impact, with the location, triggering scenario, consequence, and smallest useful fix or test. For a dedicated readability review, use `review-readability` in review-only mode when available. Stop after the review.

## Understand the change

1. Read the relevant repository instructions, the code being changed, a caller, and nearby tests. Follow local conventions for naming, dependencies, and tooling.
2. Identify the observable result and what must stay the same. Pick a concrete input and expected outcome. For a bug, reproduce the failure. For a refactor, capture existing behavior before changing it.
3. Find where the decision belongs. Trace a value from its source to its use. Fix the rule at its owner so every affected caller gets consistent behavior. Check for callers with different requirements.

## Choose the simplest design that works

- Name functions for what they do and values for what they represent. Include units where mistakes are plausible, such as `timeoutMs` or `priceInCents`.
- Ask whether two pieces of code must change together. Share a business rule when the answer is yes. Keep independent rules separate even if their implementations happen to match today.
- Add a dependency, abstraction, or configuration option only when you can name a current requirement it solves better than the existing tools. Avoid designing for hypothetical callers.
- Keep the diff focused. Preserve existing public contracts unless the task changes them. Update affected callers and documentation when a contract changes. Leave unrelated cleanup alone.

### Format declarations, branches, and final returns

- Keep related `const` declarations together. Leave exactly one blank line between the last `const` and the next statement in the same scope, even after a single declaration. This applies before an `if`, a function call, a `return`, or any other statement. Skip the blank line at the end of a block or file.
- In languages that use braces for blocks, wrap every `if`, `else if`, and `else` body in braces. Put the body on its own line, even for a single statement or an early return.
- Leave exactly one blank line between consecutive, independent `if` statements in the same scope, including early-return guards. Keep each `else if` or `else` attached to its preceding branch without a blank line.
- Leave exactly one blank line before a final `return` that follows other statements in the function body. Skip the blank line when `return` is the only statement in a function or guard clause.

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

For a sequence of operations, name compound business predicates, meaningful transformations, and multi-key comparators. Make tie-breakers explicit. Replace nested ternaries with direct branches. Separate transport, input validation, and business decisions when mixing them obscures the flow.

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
3. Choose inputs that would expose a plausible mistake. Exercise both sides of a boundary, unsorted data with ties, or failure followed by recovery, as appropriate. For shared work, check both sharing and isolation.
4. Run focused tests and the relevant repository checks. If automated coverage is unavailable, exercise a concrete example and record the result. Never weaken a test to hide a failure.

## Run one readability pass

For a small, obvious edit, read the diff yourself. For substantial changes, run a separate readability pass after the first checks. Treat a change as substantial when it introduces interacting business rules, complex branching, or several responsibilities such as fetching, validating, and transforming data.

1. If delegation is available and permitted, give a fresh reviewer the task, the exact diff or owned files, relevant constraints, and test commands. Point it to `review-readability` by name or the sibling file `../review-readability/SKILL.md`. Wait for it before editing the same code. For implementation tasks, adapt this handoff to the assigned scope.

   > Use $review-readability to refactor only the assigned changes. Preserve behavior and public contracts. Check branch braces and blank lines after `const` groups, between independent `if` blocks, and before final returns. Leave unrelated edits intact. Run the focused checks and report what changed, any concerns, and anything unverified.

2. If delegation is unavailable, perform the pass yourself using the same review skill. If the skill is unavailable, use this fallback locally or give it to the reviewer. Read the call sites with comments hidden, name decisions hidden in callbacks, simplify nested branches, separate validation from business rules, and inline helpers that add no meaning.
3. Inspect the result. Apply `no-comments` to the final diff within scope, including any reviewer edits. Check the changed code against [the formatting rules](#format-declarations-branches-and-final-returns), including spacing between independent `if` blocks. Keep only changes that improve clarity within scope. Check error paths, timing, ordering, and public contracts. Rerun affected checks after edits. Report what changed, what passed, and any uncertainty. Distinguish an independent review from a self-review.
