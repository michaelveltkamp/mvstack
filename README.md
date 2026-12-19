# mvstack

My personal stack of AI skills.

## Skills

### [Write good code](skills/write-good-code/SKILL.md)

Build a feature, fix a bug, or refactor existing code. Find where the business rule belongs, make it readable at the call site, and test the behavior a caller sees.

> Use $write-good-code to fix the search results. If I type a second query before the first one finishes, the older response sometimes replaces the newer results. Add a regression test.

### [No comments](skills/no-comments/SKILL.md)

Clean up an existing project or just the current diff. Delete narration, give hidden decisions a name, and turn warnings into rules the code enforces. Keep an explanation only when a verified external constraint, such as a browser bug, forces a choice the code cannot explain.

> Use $no-comments to clean up the entire src/ directory. Preserve behavior and show me why each remaining explanation is necessary.

### [Review readability](skills/review-readability/SKILL.md)

Read a change from the next maintainer's perspective. Find hidden business decisions, tangled conditions, and helpers that make the code harder to follow. By default, the reviewer suggests specific rewrites and leaves files untouched.

> Use $review-readability to review the invoice client. Show me the smallest change that would make the sorting rules easier to understand.

To apply the changes, ask for a refactor.

> Use $review-readability to refactor the invoice client. Preserve its public API and run the existing tests.

### [Demonstrate skill](skills/demonstrate-skill/SKILL.md)

Turn two agents’ solutions to the same task into a looping GIF. Follow each edit in place, watch extracted code move into its new function, then compare both versions side by side.

> Use $demonstrate-skill to show how $write-good-code handles a small TypeScript refactor. Give two agents the same task and make a GIF for the README.

## Write good code in action

Each example uses two independent Terra agents. **Before** shows the solution without the skill. **After** shows the solution with `write-good-code`. The animations use excerpts from their code, with line breaks adjusted for the screen.

### Restocking products

How many units are available after reservations? Watch the two copies of that calculation move into `availableStock`. The filter then reads `.filter(needsRestock)`.

![Two copies of the stock calculation merge into availableStock, then the filter condition moves into needsRestock.](docs/demos/restock.gif)

### Handling returns across two files

Damaged orders get 90 days for a free return. Other eligible orders get 30 days and pay a fee. Follow the deadline calculation in `order.ts`, then see how `returns.ts` makes the reason for a fee waiver explicit.

![The return window gets a name in milliseconds in order.ts. In returns.ts, waiveFee uses order.damaged directly instead of inferring damage from a zero fee.](docs/demos/returns.gif)

## How they work together

Install `no-comments` alongside `write-good-code`. Every `write-good-code` invocation applies it automatically within the task's scope, including during review-only requests. You can also run `no-comments` on its own.

For substantial changes, `write-good-code` runs the first checks and asks a fresh agent to use `review-readability` when the host supports and permits delegation. The implementing agent checks the final diff and reruns affected tests. Small edits get a quick self-review.

If the agent cannot delegate, it performs the review itself. If `review-readability` is unavailable, `write-good-code` includes a short review checklist.
