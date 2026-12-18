# mvstack

My personal stack of AI skills.

## Skills

### [Write good code](skills/write-good-code/SKILL.md)

Use this skill when building a feature, fixing a bug, refactoring, or reviewing a change. It helps an agent decide where a rule belongs, when to share code, and how to test the result.

**If the code needs a comment to explain what it does, rewrite the code first.** Give the decision a name, simplify the logic, or turn the warning into a rule the code enforces.

Example prompt for an agent with the skill installed

> Use $write-good-code to fix the search results. If I type a second query before the first one finishes, the older response sometimes replaces the newer results. Add a regression test.
