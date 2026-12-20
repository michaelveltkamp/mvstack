---
name: refactor
description: Restructure existing code in small, verified steps while preserving observable behavior. Use to untangle a function, consolidate a rule across callers, or change internal boundaries without changing the public contract.
---

# Refactor

Start with the change a maintainer struggles to make. Finish when that change has one obvious home and the original behavior still holds.

## Draw the boundary

1. Read the repo instructions, the named code, its callers and the closest tests. For an unspecified target, inspect staged, unstaged and relevant new files. Ask for a target if there is no clear one. Protect unrelated edits.
2. Name the friction in one sentence. Trace the decision through at least one real caller. Check whether similar branches answer the same question and must change together. Keep coincidentally similar policies separate.
3. State what callers observe. Include types and exports, return values, input mutation, identity, ordering, error paths and the timing and number of side effects where relevant. Flag suspected bugs separately. Preserve even surprising behavior unless the user authorizes changing it.
4. Edit by default for a refactor request. For a plan or review, give the steps and checks without modifying files. If the code is already clear, explain why leaving it alone is cheaper.

## Capture behavior first

Run the focused checks against the original. Add a characterization test through a public entry point when a consequential branch is uncovered. Choose inputs that would catch the tempting wrong rewrite. Record existing failures separately. If no runner exists, compare concrete inputs and outputs in a small local harness or trace them by hand and say which you did.

For example, a warehouse may ship an exact fit but only advertise an item as plentiful when it has a spare unit. Exercise both callers at the threshold. Share the available quantity. Preserve the two comparisons.

## Make one move at a time

- Start with one reversible edit. Name a decision, separate a calculation from its side effects, or move a shared policy to its owner. Read the callers again after each move.
- When a predicate is repeated, give it one domain name and let each caller keep its own outcome. Keep short-circuit checks ahead of expensive or unsafe work. Preserve rounding order and tie-breakers. Avoid replacing a sequence of awaited operations with concurrent work.
- Make the smallest interface the current callers need. Remove a redundant layer when it only forwards arguments. Avoid a new dependency, option or generic framework without a concrete use.
- Apply the [write-good-code formatting rules](../write-good-code/SKILL.md#format-declarations-branches-and-final-returns) to changed code. Use braces for branches in brace-based languages. Leave exactly one blank line after a `const` group before the next statement, between independent `if` blocks in the same scope, and before a final `return` that follows other statements. Keep `else if` and `else` attached. A lone `return` needs no leading blank line. Keep required directives and external constraints intact.
- Rerun the affected checks as you go. If a move changes the contract, undo only that move and reassess. Never update expected values just to make the refactor pass.

## Prove equivalence

Compare the final diff with the boundary. Run the same examples again, plus relevant type, lint and integration checks. Verify every affected caller and remove temporary scaffolding. Report the simpler decision or dependency, the preserved behaviors with specific before/after evidence, and any unverified risk or separate bug. Distinguish executed checks from proposed ones.
