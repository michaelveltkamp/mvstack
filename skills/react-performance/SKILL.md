---
name: react-performance
description: Investigate slow React interactions, expensive renders, effect loops and broad subscriptions. Use profiler evidence or concrete work counts to identify the cause and propose a measurable fix without editing the project.
---

# React performance

Start with a user interaction and a unit of work. Keep the audit read-only. Use the named screen, trace or change. If none is clear, ask which interaction feels slow. For a combined audit, reuse its evidence and scope.

## Establish a baseline

- Read repository instructions and trace the event into state writes, subscriptions, render work, commits, effects and browser work. Check which build and compiler settings apply. Separate network waits, script execution and layout or paint.
- Reproduce the same interaction with representative data when safe. Record the build, input size and environment. Use the React Profiler for commits and render cost, a browser trace for main-thread and layout work, or supplied measurements. Distinguish development Strict Mode diagnostics from production behavior.
- If tools are unavailable, derive a count from a specific code path and state assumptions. For example, 300 rows each scanning 100 tags can perform up to 30,000 comparisons per render. That is a bound, not a measured delay. Never invent timings or claim a speedup from source alone.

## Locate the first avoidable work

1. Trace what changes and which consumers actually need it. Check parent updates, provider values, selector breadth, unstable snapshots, changing keys and effects that write state again. Distinguish rendering from remounting. A render count alone does not establish a problem.
2. Look for an earlier way to remove the work. Localize the high-frequency write, narrow the subscription, derive data directly, batch repeated lookups or move a stable child outside the updating subtree. Preserve ordering, duplicate keys, selection, focus and freshness.
3. Consider memoization only when a specific expensive operation repeats with stable inputs. Check every dependency, prop, callback closure and context update. Account for comparison and memory cost. Explain what invalidates the cache. Avoid blanket wrappers.
4. Distinguish eliminating work from delaying it. For scheduling, debouncing or virtualization, check stale results, keyboard navigation and user-visible timing. Keep input feedback immediate.

For example, if typing a private note rerenders a costly chart, inspect whether anything outside the editor consumes the draft. Moving the draft into the editor can remove the parent update. Confirm that saving still updates the chart when it should.

## Report and verify

For each material finding, give a location, interaction, cause, evidence and smallest proposed change. Label measured costs, derived bounds and unverified hypotheses separately. Provide the exact replay and metric for a before/after comparison. Repeat under the same conditions, compare multiple samples where possible and check correct output. If no change was run, give a verification plan and leave the result open. If the evidence does not justify an optimization, say so. Report uncovered paths without speculative fixes.
