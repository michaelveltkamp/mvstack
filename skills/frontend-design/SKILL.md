---
name: frontend-design
description: Design and implement a website, landing page, dashboard, app screen or component. Use for visual redesigns, layout, typography, color, UI polish, or removing generic AI design patterns. Also use for a visual critique when requested.
---

# Frontend design

Make the first useful thing on the screen specific to the people using it. For a build or redesign, deliver working UI. For a critique or design discussion, leave files unchanged.

## Choose a direction

1. Read the brief, project instructions, neighboring screens, components, tokens, copy and available assets. Inspect the current screen before changing it when possible. Keep existing behavior, routes, data and accessible interactions. Stay within the requested surface.
2. Name the visitor, the decision they face and the content they need to make it. For a new page, consider two different ways to arrange that content. Choose the one that makes the decision easier on a phone. For a small edit, follow the surrounding hierarchy.
3. Pick one visual idea from the subject. Decide what draws the eye first, what lines up, and what can recede. If swapping the logo and nouns would leave a plausible page for an unrelated business, revisit the composition before coding.
4. Choose type roles, spacing, surfaces and the primary action using existing tokens. For a new system, define a small reusable scale. Read the [pattern checklist](references/patterns.md) before building and use it again on the rendered result.

For example, visitors to a cinema choosing a film might scan a strip of stills and titles. Visitors with a free hour tonight need the next screenings in time order, with duration and available seats aligned. The same films and branding lead to different layouts.

## Apply these limits

- Use sentence case for titles, headings, labels and actions. No all-caps styling, widely spaced uppercase captions or redundant labels above headings. Preserve proper names, acronyms, codes and the language's capitalization rules.
- Use solid fills. No decorative gradients on text, buttons, backgrounds, borders, overlays or pseudo-elements. Remove glow, blurred color blobs and glass effects too.
- Use neutrals and at most one accent hue for emphasis across the surface. Reuse its shades. Keep necessary status and data colors tied to stable meanings with labels or shapes. Leave natural colors in photography and artwork intact.
- Use hierarchy, alignment and real content to give the page character. Remove gratuitous badges, icon tiles, nested cards, filler sections, fake metrics and automatic entrance effects. Do not trade them for another stock theme.

Apply these limits to new work and remove violations within a requested redesign. Only make a specific exception for an explicit user direction, required brand treatment or faithful reference match. Keep the exception local. A vague request like “make it premium” grants no exception. Avoid changing shared styles outside scope.

## Build and check

Use the project's stack and primitives. Make controls work, keep focus visible, respect reduced motion and provide meaningful feedback. Check the relevant loading, empty, error and success states. Use real content where supplied. Keep sample data identifiable in prototypes.

1. Inspect the rendered surface at phone and desktop widths. Check the first view and the full page. Try a long title, keyboard navigation and the primary action. Look for overflow, lost context, weak contrast, clipped menus and misleading affordances.
2. When browser evaluation is available, run [inspect.js](scripts/inspect.js) in the page at each width. With Playwright and Node, use `await page.evaluate(await readFile(scriptPath, 'utf8'))` with `readFile` from `node:fs/promises` and the path to that file. Keep the script out of the shipped app.
3. Review the reported uppercase text, CSS gradients and color inventory against the limits. Group shades by role. Inspect icons, images, SVG, shadow roots and interaction states visually. The script samples the current document and cannot judge intent. Without browser access, check markup, utility classes, tokens and CSS directly, including responsive overrides.
4. Fix in-scope violations and repeat the checks. Run relevant project tests. Summarize the key choice, checks performed, exceptions and any unverified behavior. For critique only, give prioritized issues with locations, user impact and concrete replacements.
