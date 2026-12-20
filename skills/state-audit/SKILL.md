---
name: state-audit
description: Audit frontend state ownership, lifetime and synchronization across local state, URLs, stores and server caches. Use for stale views, lost drafts, duplicated state, conflicting flags or async races. Report findings without editing.
---

# State audit

Find the first transition where the screen and the user's intent disagree. Leave files unchanged. Use the requested scope or current change. Ask for a target if neither is clear. In a combined audit, reuse its scope and evidence.

## Map the values that drive the screen

Read local guidance, components, hooks, store selectors, route handlers, cache keys and relevant tests. Start from the value the user sees or submits. For each important value, trace where it originates, who writes it, who reads it, its identity key, and when it must survive or reset. Follow the write back to the next render.

- **Derived value** — If current inputs determine it entirely, compute it when reading or rendering. Trace the extra render or stale snapshot before recommending removal of a mirrored copy. A memo is a performance choice.
- **Editable draft** — Record when editing starts, which entity the draft belongs to, and what save, cancel, refresh, navigation and failure mean. Preserve intentional divergence from server data. Avoid resetting on every new object reference. Scope a key to the smallest subtree that must reset.
- **Navigation or shared state** — Check back, forward, reload and multiple consumers. Use the URL for shareable navigation when required. Keep transient UI state near its consumers. Avoid duplicating server cache entries in a global store.
- **Remote data** — Trace identity through query keys, request parameters, invalidation and optimistic rollback. Check whether an old completion can overwrite a newer success or undo a later edit. Guard success, failure and cleanup paths.

## Exercise transitions

Pick the most plausible conflicting pair of writes. Record the starting state, ordered events, expected visible result and actual result. Try rapid changes, same-identity refresh, different-identity selection, or failure followed by retry. Check intermediate renders as well as the final one. Distinguish an impossible flag combination from a valid refresh with stale data still visible.

For example, type a new title on record A, refresh A, then open B. A refresh should preserve an unsaved draft when that is the editing contract. B must never submit A's title. Keying the editor by record ID resets its local state on a switch. If returning to A must restore its draft, store drafts by ID instead. Confirm the intended lifetime before choosing.

## Report the smallest correction

Give the location, conflicting owners or missing identity, a reproducible sequence, visible consequence and a minimal proposed rewrite. State who owns the value afterward and when it resets. Pair each fix with a regression check including a case where data must survive. Label traces and assumptions separately from executed tests. Rank by user impact. If no issue is supported, report coverage and any missing evidence. Do not prescribe a state library migration without a demonstrated need.
