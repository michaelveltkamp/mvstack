---
name: component-review
description: Review frontend component boundaries, props, composition and interaction contracts. Use when a UI is hard to reuse, a component has conflicting modes, or a change affects keyboard, focus or accessible behavior. Report recommendations without editing.
---

# Component review

Read a component through its consumers. A useful boundary lets a caller express an intent and leaves the component responsible for delivering the interaction.

## Follow one interaction

1. Read the repo guidance, requested screen or diff, public props, real call sites, child primitives and nearby interaction tests or stories. Without a target, use the current change or ask if none exists. Work read-only. For a combined audit, use its scope, evidence and reporting format.
2. Walk a specific journey from the user's action to the callback and visible result. Include the loading, empty, error or disabled branch that matters here. For a shared component, compare two callers with different needs.
3. Identify who owns the business decision, who renders it, and who handles interaction mechanics. Find the smallest change that prevents a concrete misuse. Keep cohesive markup together even when the file is long.

## Check the contract

- Try omitting a required callback, combining modes or passing a stale selection. Can the current API express an impossible state? Show a realistic bad call and the resulting failure. In TypeScript, prefer a discriminated union when modes need different data. Use a single value when it can represent all valid cases.
- Read a caller after the proposed change. Prefer an explicit action or composed child over forwarding a growing list of booleans. Keep feature-specific routing, permissions and mutations with the caller when a generic primitive cannot know them.
- Inspect the rendered DOM, including wrappers. Check names, labels, native semantics, nested interactive controls, default form submission, keyboard activation, disabled behavior and focus after opening, closing or removing an item. Use an existing accessible primitive when it already owns these details.
- Check what remounts when props, keys or conditional wrappers change. Identify which user input or focus would be lost. Avoid splitting components or introducing context solely to satisfy a size or prop-count rule.

For example, a row that navigates and also exposes a delete action needs independently operable controls. Put a link and a button next to each other. Stopping click propagation alone leaves keyboard behavior and markup unresolved.

## Return a review

Lead with the most consequential caller-visible failure. For each distinct finding, give the path and line or symbol, triggering call or action, observed or inferred impact, smallest proposed API or markup change and an interaction check. Show a short caller and component excerpt together when the API changes. Identify any consumers needing migration. Mark untested browser behavior explicitly. If no material issue is supported, say what you checked and stop. Leave files unchanged.
