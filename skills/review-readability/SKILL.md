---
name: review-readability
description: Review an existing diff, pull request, file, or function for readability. Use for a dedicated second pass after substantial implementation, or when asked to simplify code, name hidden business rules, or reduce nesting. Suggest concrete rewrites by default. Apply them only when asked to edit or refactor.
---

# Review readability

Read the change as the next engineer who has to modify it. Find decisions that take effort to reconstruct. Leave clear code alone.

## Set the scope

- Start with the requested diff, files, or symbols. If no target is named, use the current change, including staged and unstaged edits and relevant new files. If there is no identifiable change, ask for a target.
- Read the applicable repository instructions, a caller, and the relevant tests. Separate the requested changes from unrelated work in the same files.
- **Review only** is the default. Leave files unchanged and give a concrete rewrite for each actionable finding.
- **Refactor** when the user or implementing agent explicitly requests edits. Stay inside the assigned change. Preserve the public API, observable behavior, error handling, side effects, and ordering. Report potential behavior bugs separately.
- Perform one pass yourself. Do not start another review or invoke the implementation skill.

## Read the call site first

Hide comments and helper bodies. Can you tell which records qualify, what gets calculated, and how the outcome is chosen? Open the implementations to verify your interpretation. If a name misled you, fix the name or the boundary.

| What to inspect | How to improve it |
| --- | --- |
| A compound condition in a filter, branch, or JSX expression | Name the decision as a positive question. Keep an obvious property check inline. |
| A transformation that hides a calculation | Name the resulting domain value. Include units where they matter. |
| A nested ternary or several sorting keys | Use explicit branches. Give a comparator a name and make the tie-breaker visible. |
| A long validation expression or an unchecked cast | Group checks by concept. Validate unknown input at the boundary and construct the checked value. Preserve which inputs are accepted. |
| A function mixing requests, parsing, and business rules | Isolate the parts that change independently. Keep the sequence of operations visible. |
| A comment explaining local mechanics | Express its meaning in names or control flow. Preserve contracts, required directives, and verified external constraints. |
| A chain of tiny helpers | Inline the ones that only restate syntax or force the reader to jump between files. |

Prefer the smallest rewrite that resolves the ambiguity. Avoid imposing line counts, adding abstractions for their own sake, or turning formatting preferences into defects.

### Example

A reader should be able to follow the invoice policy without decoding arithmetic and tie-breakers inside callbacks.

```ts
const invoices = [...latest.values()]
  .filter(hasOutstandingBalance)
  .map(toOutstandingInvoice)
  .sort(compareOutstandingInvoices)

function hasOutstandingBalance(invoice: Invoice) {
  return invoice.status === 'open' && invoice.totalCents > invoice.paidCents
}

function toOutstandingInvoice(invoice: Invoice) {
  return { id: invoice.id, outstandingCents: invoice.totalCents - invoice.paidCents }
}

function compareOutstandingInvoices(a: OutstandingInvoice, b: OutstandingInvoice) {
  const difference = b.outstandingCents - a.outstandingCents

  if (difference !== 0) {
    return difference
  }

  if (a.id < b.id) {
    return -1
  }

  if (a.id > b.id) {
    return 1
  }

  return 0
}
```

Check that a fully paid invoice still drops out, larger balances come first, and equal balances keep the original ID ordering. Changing string comparison to locale-aware sorting could silently change that contract.

## Check the result at the call site

Before finishing, inspect each changed pipeline, even if another finding seemed more important. For each of these patterns, apply the rewrite in refactor mode or show it in review mode.

- Extract a compound eligibility filter into a named predicate, a derived quantity into a named transformation, and a multi-key sort into a named comparator. Read the resulting sequence aloud. It should tell the reader what qualifies, what is produced, and which ordering applies.
- Split single-line guards that check several fields into separate checks by field or concept. Give each repeated constraint one name. Read the resulting validator again to confirm each failure condition is easy to locate.
- Keep a callback inline if it is trivial or extraction would obscure context. If a substantial decision stays inline, explain the specific trade-off in your review.

## Finish the pass

- In review mode, lead with the highest-impact finding. For each, name the location, the decision a reader could misinterpret, and a minimal replacement snippet or diff. Include a relevant behavior check. If there is no material issue, say so and stop.
- In refactor mode, run focused checks before and after the edit when available. Compare the final diff with the assigned scope. Resolve regressions from your edits without weakening tests. Summarize the changes, checks run, and anything unverified.
