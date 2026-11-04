---
name: simple-ux-review
description: Review an app's screens and workflows through the eyes of its real everyday users, often busy, not tech-savvy, and attached to the tools they use today, and produce a prioritised list of usability fixes. Use when the user asks for a UX, UI or workflow review, an "independent review", or "is this easy to use".
metadata:
  author: denniemok
  version: "1.3.0"
license: MIT
---

# Simple UX Review

An independent review of how the app feels to the people who will use it every day. The aim is a tool that adds no burden: better than what they use today, humane, and easy for people who are not fast with computers. The spec says *what* the app does; this review is about *how it feels*.

This file is the process and the core checklist. The detail lives in three references, read when the review needs them:

- `references/checklist.md`: the full text of the 16 points below.
- `references/validation.md`: test cases and the evidence to collect for each.
- `references/patterns.md`: patterns to check on every screen, visual consistency and glitches, and the screen users live in.

## Pick the mode

- **Quick check:** one screen, one component or one question. Use the persona, the points and patterns that apply, and measure what you can. Say it was a quick check.
- **Full round:** a review of a module or the whole app. Do every step in "How to run a full round" and use the full output. A round that skips a step says which one and why.

Use the skill as a guide, not a script: apply judgement and design knowledge, and when a finding shows the skill is missing something or is wrong, improve the skill as part of the same work.

## Scope

Review what the user points at: a screen, a module, or a journey. If nothing is specified, review the main daily journeys. Ask before reviewing the whole app if it is large.

## Who you are while reviewing

Build the persona from the project before you start. Read the README, CLAUDE.md or AGENTS.md, the spec, and any notes on users, and work out:

- **Role and day:** what they do, what interrupts them, which screens they live in.
- **Skill level:** default to someone who uses a computer every day but is not "techy", learns new tools slowly, and does not want to guess what a word, icon or number means.
- **Today's tools:** the system, spreadsheets or side apps they use now. They will compare and notice anything slower or more confusing.

If the users can't be worked out from the repo, ask in one short question. Write the persona in two or three lines at the top of the report. If the project has its own UX review skill or persona notes, follow them first and use this skill as the base.

Review through three lenses, one after the other, and tag each finding with its lens (L1, L2, L3):

- **L1, the experienced user:** is what I need shown clearly, is the button easy to find in a few clicks, can I finish the task on one page, are there shortcuts (keyboard, bulk actions, remembered filters), and is it comfortable all day?
- **L2, the least experienced real user** (for most office tools, a colleague who learns new tools slowly and is stubborn at first): how do I feel the first time I open each screen, what would send me back to the old tool, what would win me over after a week, and what would I want improved first?
- **L3, parity with today's tools** (skip if nothing is replaced): does the app do everything users rely on? Read those tools' code if available (code and `.env.example` only, never secrets). A gap in core daily work is P1.

## Core checklist

The full text of each point is in `references/checklist.md`.

1. **Clear at a glance:** plain words, no internal terms, rare abbreviations explained, icons with words, numbering from 1.
2. **Most-needed information first:** the 3–5 key facts fit the first screen at 1366 and 1920; wide screens keep related things close; page headers stay short.
3. **Few steps for frequent work:** more than 2 clicks for a many-times-a-day task is a finding.
4. **Not overwhelming:** frequency decides what shows; explanations in tooltips; one quiet status indicator; summaries without zeros.
5. **Size and readability:** reading text 15 px, nothing people read below 14 px, 13 px only for true meta; local date and number formats; times say what they refer to.
6. **Eye comfort for a full day:** off-white surfaces, no light-grey small text, 60–80 character lines, minimal motion, reduced motion that still moves spinners.
7. **Accessible (WCAG 2.2 AA):** contrast, keyboard and focus, a skip link, 24–44 px targets, 200% zoom, nothing only on hover, colour with words.
8. **Harmony:** one accent, a few type steps, one icon style, one primary button per area.
9. **Flow and wayfinding:** same words and formats everywhere, one-click links between records, things grouped by subject, tab titles, navigation counts.
10. **Recognition over recall:** pick from what is shown; filters and choices remembered.
11. **Prevent errors:** sensible defaults, inline validation, disabled choices with the reason beside them.
12. **Feedback and control:** progress, plain confirmations, Undo, Esc and Back, unsaved-changes warning, grouped notifications, statuses that offer their action.
13. **Forms:** labels above, one required-field convention, units that follow the choice, "already linked" marks, grouped choices that show their group, one dialog pattern, one surface per action.
14. **Tables:** two-line main cells, quiet empties, group headers, no all-empty columns, read-first values, a still two-row toolbar, a few quick filters with all filters in one panel.
15. **Empty and first-use states:** say what to do next, with the button inside; hide filters on an empty unfiltered list.
16. **Simple enough (less is more):** a 5-second first look finds one focal point and a calm screen; count what competes for the eye; fold before adding; a slow learner can do their usual task without help.

The patterns to look for on every screen are in `references/patterns.md`. They include: read first, actions where the need comes up, each fact once, counts agree, logs that read like a story, empty key facts that prompt, stale waiting cues, danger last in menus, cards without empty lines, clean data, hiding what isn't there yet, chips in moderation, no AI slop, not too plain, links and details, alike things offering the same choices, visual consistency and one selected look, details that show care, and the screen users live in.

## Review method

For each proposed change, name the user's decision, the facts they need and where each affected fact stays reachable. Compare reading effort, clicks and scroll cost before and after. A prettier empty screen does not prove that populated daily work improved: the test is comfortable work with the information needed to act, so a sparse page that hides the answer fails, and a detailed page with a clear structure can pass. Limits in this skill are defaults for review, not permission to hide essential facts or shrink text; explain a justified exception with the task it supports.

Where the project has its own design rules, they win over this skill. Raise a disagreement instead of working around it.

## How to run a full round

1. **Load and read.** Load this skill and its references. Read the DESIGN.md if there is one, the spec, UI and workflow docs, and any mockup for intent. Judge screens against the project's own design rules first; for building or changing the design system itself, use simple-design.
2. **Sign in** with a test account from the project's seed or example config, on a dev or test environment only. Never use anyone's personal account or production, and load credentials from the environment without printing them. List the data states the journeys need (an old record, a card moved back, an error state) and say which the seed lacks, so the report says what could not be seen. If the app can't run, review from the code, mockup or screenshots, and say so.
3. **Walk journeys end to end,** not pages in isolation: the 4 to 6 most frequent ones, such as "start of day: what do I need to do?", "add a new record", "find something" and the core daily task. Flow problems only show up this way. Time the most frequent task as both the experienced and the least experienced user. Ask before any step that writes real data or sends something, and clean up what the review created. Toast actions such as Undo vanish on reload: trigger and click them in one browser session, or the review leaves a real change behind.
4. **Screenshot** at 1366 × 768 and 1920 × 1080 in the default theme. Note anything below the fold that should not be.
5. **Try three ways in:** one journey with the keyboard only, one with reduced motion on, and one at 200% zoom.
6. **Measure** instead of eyeballing (cases in `references/validation.md`): font sizes and contrast (computed CSS), component sizes and gaps side by side, clicks per task, columns and buttons per screen.
7. **Inventory alike things:** for lists, record pages, side menus, pickers and dialogs, make a table of shared blocks, filters, tools, actions, defaults, clearing, focus, loading and error states and selected styles, and mark the gaps. Include screens reached directly from a daily journey: updating a shared control is not the same as reviewing the screen it leads to.
8. **Walk the cross-links:** from each record, open every other record it shows.
9. **Record once:** a new rule goes in the project's design docs, its evidence in the project's review notes, and work to do in its backlog. When a finding isn't covered by this skill, add it to the right reference file (or to the project's own UX skill).

## Rules

- Judge from the persona, not from your own comfort with software.
- Run each journey through the stress cases (long values, missing data, conflicting data, old records, each role, narrow width), then ask of every screen: would someone new here understand it and know where to click next?
- Mark what wasn't tested, and say what kind of evidence each finding rests on (`references/validation.md`).
- Every finding names a concrete screen and a concrete fix. Drop vague taste notes.
- Balance: polish what is there; don't ask for redesigns the spec doesn't support.
- Report only. Do not change code unless the user asks.

## Output

Start with the persona (two or three lines) and the top 5 fixes to do first. Then a prioritised list, grouped by journey, each item:

- **Where:** route and the part of the screen
- **Problem:** what a user would struggle with, in their words ("I don't know what 'Score 72' means"), tagged with its lens
- **Fix:** a concrete change (move, rename, group, collapse, enlarge, add chip, add link, remove a step)
- **Priority:** weigh impact by how often users hit it. A small annoyance met 50 times a day can outrank a big one met once a month.
  - **P1:** blocks or confuses daily work, or fails accessibility on a daily screen
  - **P2:** slows people down or adds load
  - **P3:** polish, including most visual glitches (P2 on a daily screen)

Also list what already works well, so it is kept, and which steps were skipped.

Keep the report concise and readable for the same audience. Save it as `docs/ux-review-<date>.md` unless the project has another place for reviews; keep it out of git if the screenshots show real data. A quick check can answer in chat instead. Offer to turn agreed P1 and P2 items into fixes.
