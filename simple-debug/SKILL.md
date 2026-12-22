---
name: simple-debug
description: Find serious bugs before ship, or trace a reported bug to its root cause. Use when the user asks to debug, hunt bugs, or find why something breaks. Reports only, does not fix unless asked.
metadata:
  author: denniemok
  version: "1.3.0"
license: MIT
---

# Simple Debug

Scan for high impact issues only. Scope is what the user names: files, a feature, or a symptom. If they name nothing, use the current diff or the files changed in this session, or the whole codebase if there are none. If a symptom is given, trace it to the root cause first.

## Look for problems that

1. Break core logic or core workflows
2. Cause crashes or runtime failures
3. Corrupt data or produce invalid states
4. Block user actions or ruin the user experience
5. Introduce security risks or unsafe behavior
6. Fail silently: an error caught and shown as an empty list or a blank screen, or a step marked done when its work was skipped
7. Hide or block a working feature: a pre-check that can be wrong (still loading, cold cache, a failed call read as "off")

Ignore style issues, harmless edge cases, and personal preferences.

## Rules

- Read the code paths involved before claiming a bug. Trace real inputs through the logic.
- With a symptom, reproduce it first when you can, and read the actual state instead of guessing.
- With a symptom, look for a common cause first, such as one helper or shared state behind several screens, before listing places one by one.
- Before suggesting a guard, ask whether the bad state should exist at all. If not, the fix belongs where that state was produced, and a guard would only hide it.
- If fixes for the same symptom have already failed twice, write down the assumption they shared and test it before suggesting another.
- When you find a bug, search for the same pattern elsewhere and report the copies together.
- A search hit is a lead, not a finding. Open the line before you report it.
- If the bug may already have damaged data, say how to count the affected rows with a read-only query. Do not run it against a real database without asking.
- Report only what you can explain with a concrete failure scenario. Drop guesses.
- Separate real bugs from engineering tradeoffs. Mention a tradeoff briefly, never as a bug.
- Report only. Do not change code unless the user asks.

## Output

For each bug:

- `file:line`
- What breaks, and the input or state that triggers it
- A one line suggested fix

End with a verdict: safe to ship, or not, and the blockers. If nothing serious is found, say so plainly.
