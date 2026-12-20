---
name: demonstrate-skill
description: Create a short, looping before-and-after GIF showing how an agent skill changes code. Use for requests to demonstrate a skill in action, compare two agents on the same task, or animate a refactor for a README.
---

# Demonstrate a skill

Start on real code. Help the viewer follow a decision from the original expression to its new home.

## Get two independent versions

1. Read the target skill. Pick a small, realistic task that makes its effect visible. Prefer one decision readers can recognize quickly. Use a second file when it shows how a caller uses the rule.
2. Give two fresh workers the same starting files, task, constraints, model and reasoning effort in separate directories. Use the requested model when available. Keep the target skill and its dependencies out of the first worker's context. Give only the second worker the skill. Keep both workers blind to the other solution and the intended comparison.
3. If the user supplies both versions, use those directly. If independent workers are unavailable, ask for the two outputs or permission to illustrate a refactor with one agent. Label an illustration accurately.
4. Choose comparable excerpts. Preserve the actual code at both ends, including good decisions shared by both agents. Reflow whitespace only where safe. Never weaken the baseline, hide a behavior difference or present a tie as a win. If the differences are minor, explain that and choose a more revealing task with the user.

## Plan the motion

Copy [restock.json](assets/restock.json) for one file or [autocomplete.json](assets/autocomplete.json) for multiple files into a working directory. Keep the originals intact.

- Set `skill` to the target name. Give each scene a `file` with its language extension, a `before` array of source lines and a short list of `steps`. Aim for 17 lines of 70 columns per view.
- Give every step a short imperative `label` and the complete `code` array after that edit. Show one action at a time. Intermediate states explain the change between the two independent outputs.
- For a rename or rewrite, set `highlight` to the old expression and `focus` to its replacement. Fade the old code in place. Keep surrounding lines stable.
- For an extraction, set `lift` to the exact expression that moves and `focus` to the new helper name. The renderer moves every matching copy to one destination, then lights up the helper and calls. If the expression also changes, split the rewrite and the move into separate steps. Use a newline for a multiline selection, with indentation relative to its first character.
- For multiple files, follow the shared rule into its callers. Keep the filenames visible. For a move between files, show both excerpts together in one scene with a short combined filename and file labels outside the source, or adapt the renderer so the move stays visible.
- End on the original and final versions side by side for each file. Optionally set `compare` to a pair of short strings to highlight in the two columns. Check both strings still fit after wrapping.

## Render and deliver

Use Python 3.10+ with Pillow and Pygments. Install the dependencies in a virtual environment if needed. Use DM Mono and Inter Bold when available, or DejaVu Sans Mono and DejaVu Sans Bold.

```sh
python3 -m pip install "Pillow>=10" "Pygments>=2.15"
python3 scripts/render.py assets/restock.json restock.gif
python3 scripts/render.py assets/autocomplete.json autocomplete.gif
```

Run the script relative to this skill directory and substitute the working storyboard and output paths. The renderer reads the source as text and never runs the example.

Inspect the encoded GIF at README width. Check the first frame, each lift in motion, each landing, the final comparison and the loop. Shorten excerpts if readers have to squint. Keep the dark editor, colored highlights and numbered actions. Skip intros, benchmarks, test scores and outro cards.

Deliver the GIF inline with a download link. Briefly identify the change and any excerpting. Publish only when asked. For a README, use relative image paths and descriptive alt text.
