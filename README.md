# mvstack

My personal stack of AI skills.

| Section | Skills |
| --- | --- |
| [Engineering](#engineering) | [Write good code](#write-good-code) · [Refactor](#refactor) · [Code review](#code-review) · [Review readability](#review-readability) · [No comments](#no-comments) |
| [Frontend](#frontend) | [Frontend design](#frontend-design) · [Frontend audit](#frontend-audit) · [Component review](#component-review) · [State audit](#state-audit) · [React performance](#react-performance) |
| [Tooling](#tooling) | [Demonstrate skill](#demonstrate-skill) |

Each GIF compares two independent Terra agents given the same task. **Before** shows the answer without the skill. **After** shows the answer with it. The animations use the agents’ code or proposed changes, excerpted and reflowed for the screen. Intermediate frames explain the differences.

## Engineering

### [Write good code](skills/write-good-code/SKILL.md)

Build a feature, fix a bug, or refactor existing code. Find where the business rule belongs, make it readable at the call site, and test the behavior a caller sees.

> Use $write-good-code to fix the search results. If I type a second query before the first one finishes, the older response sometimes replaces the newer results. Add a regression test.

#### Restocking products

Incoming units count toward the restock target, but customers can’t buy them yet. A blank line separates the braced guard from the final `return`. Watch two copies of the same calculation move into `stockTowardTarget`, which now drives both the filter and the order quantity.

![The restocking function separates the inactive-product guard from the final return and extracts the shared stock calculation into stockTowardTarget.](docs/demos/restock.gif)

#### Keeping autocomplete results in sync

Type “ber” and then “berlin”. What happens if the first response arrives last? Both versions keep the latest results on screen. Watch how an early return in `api.ts` handles an unexpected response and how `latestRequest` makes the display rule easier to spot in `search.ts`.

![The API client returns early for a non-array response. The search handler names the latest request and wraps the display call in a braced condition.](docs/demos/autocomplete.gif)

### [Refactor](skills/refactor/SKILL.md)

Restructure existing code in small steps. Capture what callers observe, move a decision to its owner, then replay the same checks.

> Use $refactor to simplify pickup eligibility and the order label. Preserve the exact deadline and cancellation behavior.

Both versions accept an order at the exact deadline. This excerpt shows how the second version separates cancellation from the pickup window. The order label uses the same window check.

![The pickup check handles cancellation first and moves the inclusive deadline check into isWithinPickupWindow.](docs/demos/refactor.gif)

### [Code review](skills/code-review/SKILL.md)

Review a change without editing it. Trace regressions into callers, rank them by impact and suggest a focused test for each fix.

> Use $code-review to review the change to latest(). Callers still display the events in insertion order. Show a regression test.

Both reviewers caught the in-place sort. Their tests fail differently. The first reads `events[1]` after sorting has already moved it. The second checks the returned ID independently, so the failing assertion shows exactly how the array changed.

![Two proposed tests for latest. The second checks the expected ID directly, then verifies insertion order.](docs/demos/code-review.gif)

### [Review readability](skills/review-readability/SKILL.md)

Read a change from the next maintainer's perspective. Find hidden business decisions, tangled conditions, and helpers that make the code harder to follow. By default, the reviewer suggests specific rewrites and leaves files untouched.

> Use $review-readability to review the invoice client. Show me the smallest change that would make the sorting rules easier to understand.

To apply the changes, ask for a refactor.

> Use $review-readability to refactor the invoice client. Preserve its public API and run the existing tests.

### [No comments](skills/no-comments/SKILL.md)

Clean up an existing project or just the current diff. Delete narration, give hidden decisions a name, and turn warnings into rules the code enforces. Keep an explanation only when a verified external constraint, such as a browser bug, forces a choice the code cannot explain.

> Use $no-comments to clean up the entire src/ directory. Preserve behavior and show me why each remaining explanation is necessary.

### How the engineering skills work together

Install `no-comments` alongside `write-good-code`. Every `write-good-code` invocation applies it automatically within the task's scope, including during review-only requests. You can also run `no-comments` on its own.

For substantial changes, `write-good-code` runs the first checks and asks a fresh agent to use `review-readability` when the host supports and permits delegation. The implementing agent checks the final diff and reruns affected tests. Small edits get a quick self-review.

If the agent cannot delegate, it performs the review itself. If `review-readability` is unavailable, `write-good-code` includes a short review checklist.

## Frontend

### [Frontend design](skills/frontend-design/SKILL.md)

Build or redesign a screen around the decision someone needs to make. Use sentence case, solid fills and a single accent at most. Keep meaningful status and chart colors. The [pattern checklist](skills/frontend-design/references/patterns.md) pairs common AI design habits with concrete alternatives.

> Use $frontend-design to redesign our cinema schedule. Help people find a film that finishes before their last train. Keep the existing booking flow.

For a visual review without edits, ask for a critique. The bundled [browser check](skills/frontend-design/scripts/inspect.js) flags uppercase text and gradients and lists colors for review.

### [Frontend audit](skills/frontend-audit/SKILL.md)

Run all three frontend reviews on the same interaction and get one prioritized report. Install **component-review**, **state-audit** and **react-performance** alongside **frontend-audit**. The report groups symptoms that share a cause and identifies any pass that could only be completed partially.

> Use $frontend-audit to review the cart from adding an item through checkout. Give me one report with evidence, fixes and regression checks. Leave the files unchanged.

Both agents proposed a native button and a count derived from the cart. In this example we asked for a compact report in JSX. The second report connects the stale count to the extra render and asks for a replay of the supplied profile before adding memoization.

![Two cart audit reports show the same button fix. The second connects state and render work and adds keyboard and profiler checks.](docs/demos/frontend-audit.gif)

### [Component review](skills/component-review/SKILL.md)

Check the public API at its call sites, then follow the interaction through the rendered controls, keyboard behavior and focus changes.

> Use $component-review to check our shared confirmation button before we add another action. Show the proposed API and one caller.

Both reviewers replaced optional handlers with one required callback. Inside a form, the explicit `type="button"` also keeps an archive action from submitting the form.

![The confirmation component declares a non-submit button while keeping the same caller and required callback.](docs/demos/component-review.gif)

### [State audit](skills/state-audit/SKILL.md)

Follow a value from its owner to the screen and back. Find stale copies, conflicting writes and resets that erase user input.

> Use $state-audit to find why refreshing a note erases edits. Keep the draft during polling and discard it when I switch records.

The first proposal remembers drafts across records. The second keys the editor by record ID. It keeps local text through same-record refreshes and resets on a switch. It also ignores incoming text changes for the open record, which matters if untouched notes should refresh live.

![A map of drafts and a synchronization effect give way to a keyed editor with one local draft.](docs/demos/state-audit.gif)

### [React performance](skills/react-performance/SKILL.md)

Trace a slow interaction to the work it triggers. Separate profile data from estimates and give a repeatable way to verify the change.

> Use $react-performance to investigate why typing a private note renders the sales chart. Tell me what to measure before and after.

With stable chart props, memoizing the chart can skip its render. Moving the draft into `NoteEditor` keeps typing local to the editor. Replay the same keystrokes to check the effect on render cost.

![The note state moves from Sales into NoteEditor so keystrokes no longer update the chart parent.](docs/demos/react-performance.gif)

## Tooling

### [Demonstrate skill](skills/demonstrate-skill/SKILL.md)

Turn two agents’ solutions to the same task into a looping GIF. Follow each edit in place, watch extracted code move into its new function, then compare both versions side by side.

> Use $demonstrate-skill to show how $write-good-code handles a small TypeScript refactor. Give two agents the same task and make a GIF for the README.

The refactor, code review and four frontend demos use [editable storyboards](docs/demos/stories). To regenerate a GIF from the repository root, follow the [renderer setup](skills/demonstrate-skill/SKILL.md#render-and-deliver) and run the script with the matching storyboard.

```sh
python3 skills/demonstrate-skill/scripts/render.py docs/demos/stories/frontend-audit.json docs/demos/frontend-audit.gif
```
