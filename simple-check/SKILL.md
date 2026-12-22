---
name: simple-check
description: Pre-ship review of the change just made, ending with a ship verdict. Use after finishing a feature or fix, or when the user asks to check, verify, or sanity-check changes.
metadata:
  author: denniemok
  version: "1.5.0"
license: MIT
---

# Simple Check

Evaluate the change that was just made, not the whole codebase. Scope is the current diff (`git diff` and `git diff --staged`, plus new untracked files from `git status`, which `git diff` does not show), or the files changed in this session if there is no diff.

## Criteria

1. The change is logically correct and does what was intended
2. Existing functionality is intact, with no regressions, broken flows, or side effects
3. Related code is updated too, such as call sites, types, and tests. If the change fixes one instance of a pattern, the other places with the same pattern are fixed too or listed
4. Docs match the change: README, CLAUDE.md or AGENTS.md, docs folders, and other info files. Check features, setup steps, commands, env vars, config, and file trees that the change affects
5. Naming, structure, and patterns follow the repo's conventions. Existing helpers and components are reused, not copied with small differences
6. No new failure is hidden: errors are not swallowed into an empty list, a blank screen, or a success message
7. New or changed endpoints, queries, and inputs are safe: permission is checked on the server, users reach only the data they are allowed to, and their input never goes unchecked into SQL, a shell, HTML, a file path, or a URL
8. Nothing gets slow as data grows: no query inside a loop, and no loading a whole list that keeps growing
9. Nothing extra was added for a case nobody has met, such as a guard, fallback, setting, or confirm step
10. Nothing is left behind, such as debug logs, commented-out code, TODOs, or secrets

## Rules

- Read the surrounding code and usages, not just the diff.
- If the change alters what a field, function, or value means, find every reader (code, queries, views, reports, scripts) and check each one still works.
- For a change to behavior or risky code, name the one fact it is safe because of, such as "this only clears entries nothing reads", and check it by running real code, a test, or a short script. Reasoning, "it compiles", or a self-report does not count. If you could not run it, mark it unproven.
- A new or changed test must fail when the behavior breaks and keep passing when only the internals change. Flag tests that only check mocks or private helpers.
- Search for docs that mention what changed, even if they are not in the diff.
- Run the project's build, type check, lint, or tests when available. If you cannot, say what was not run.
- Report only real issues you can point to. Do not pad with nitpicks.
- When the user asks for a check, only report, and change nothing. When you run the check on your own work, fix the gaps in that work and say what you fixed. List anything outside it as a finding.

## Output

- Issues found, each with `file:line` and what to fix
- Verdict: ready to ship, or not, and the blockers
- Commit nudge: if the uncommitted changes span several files or more than one feature, add one line, such as `已累積 8 個檔案未 commit，要不要用 simple-commit 分批提交？`, in the user's language. A reminder only, never commit
