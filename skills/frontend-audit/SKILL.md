---
name: frontend-audit
description: Run component-review, state-audit and react-performance together on a frontend change, screen or user journey. Return one prioritized, deduplicated report with evidence, fixes and verification steps. Use for a complete frontend audit.
---

# Frontend audit

Run all three reviews in one invocation. Return one read-only report. Do not edit the project or publish feedback.

## Set one scope

Read the repository guidance. Start with the requested screen, PR, files or interaction. Otherwise use the current change, including staged, unstaged and relevant new files. Ask for a target if there is none. Follow callers, children, data sources and tests only as far as needed to explain the behavior.

Choose a concrete journey. Record what the user does, what should remain visible or editable, what may reset, and where the cost is felt. Read shared evidence once. Use the same revision, inputs and assumptions throughout.

## Run the three passes

Load each sibling instruction file below or invoke the equivalent installed skill by name. Give each the same scope, journey, evidence and read-only constraint. Run them sequentially yourself if needed. Keep the results internal until all three passes are accounted for. Do not recursively invoke frontend-audit.

1. [Component review](../component-review/SKILL.md) — apply `$component-review`. Inspect the component API at its callers, composition, control semantics, keyboard interaction, focus and identity. Trace each action to its owner.
2. [State audit](../state-audit/SKILL.md) — apply `$state-audit`. Trace each displayed or submitted value through writes, ownership and reset boundaries. Exercise a conflicting transition such as a late response or switching records while editing.
3. [React performance](../react-performance/SKILL.md) — apply `$react-performance`. Follow one update to the affected subtree, effects and expensive work. Use supplied profiles, safe measurements or bounded work counts. Keep timing guesses out of the findings.

If a dependency is missing, name it, use the corresponding checks above and label that pass partial. Never silently omit a pass. For a non-React target, complete the first two passes and mark React performance inapplicable with the reason. Missing profiler access limits measurement, not static inspection.

## Reconcile findings

Group observations by cause and correction. For example, mirroring filtered rows in an effect can briefly show stale rows and schedule a second render. File one finding tagged State and Performance. Explain the stale interaction first, then the extra work. Keep distinct failures separate even if they occur in the same file.

Prioritize wrong actions, lost input and inaccessible flows before minor friction. Weigh reach, severity and evidence. Resolve conflicting suggestions against the user's contract. Moving a draft closer to its editor must preserve it for as long as required. Fix unnecessary writes before adding a cache. Where a decision depends on an unknown requirement, ask a precise question instead of declaring a defect.

## Return a single report

- **Scope** — name the journey, revision or files, and checks actually run.
- **Findings** — rank by user impact across all three passes. For each, include affected areas, location, triggering steps, expected and actual behavior, evidence, minimal correction and a regression check. Label observed, code-traced and hypothetical results. Keep open questions separate.
- **Coverage** — account for Components, State and React performance individually, including clean passes, missing dependencies and unmeasured paths. Do not force a finding for each area.
- **Next step** — recommend the first change and how to verify it across all affected areas. If the audit is clean, say so and report only meaningful gaps.

When asked for a patch example, show one coherent proposal in the report. Leave the working tree unchanged.
