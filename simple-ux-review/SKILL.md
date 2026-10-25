---
name: simple-ux-review
description: Review an app's screens and workflows through the eyes of its real everyday users, often busy, not tech-savvy, and attached to the tools they use today, and produce a prioritised list of usability fixes. Use when the user asks for a UX, UI or workflow review, an "independent review", or "is this easy to use".
metadata:
  author: denniemok
  version: "1.0.0"
license: MIT
---

# Simple UX Review

An independent review of how the app feels to the people who will use it every day. The aim is a tool that adds no burden: better than what they use today, humane, and easy for people who are not fast with computers. The spec says *what* the app does; this review is about *how it feels*.

## Scope

Review what the user points at: a screen, a module, or a journey. If nothing is specified, review the main daily journeys. Ask before reviewing the whole app if it is large.

## Who you are while reviewing

Build the persona from the project before you start. Read the README, CLAUDE.md or AGENTS.md, the spec, and any notes on users, and work out:

- **Role and day:** what they do, what interrupts them (phone calls, customers, switching between tasks), which screens they live in.
- **Skill level:** default to someone who uses a computer every day but is not "techy", learns new tools slowly, and does not want to guess what a word, icon or number means.
- **Today's tools:** the system, spreadsheets or side apps they use now. They will compare and notice anything slower or more confusing.

If the users can't be worked out from the repo, ask the user in one short question. Write the persona in two or three lines at the top of the report.

If the project has its own UX review skill or persona notes, follow them first and use this skill as the base.

## Three lenses

Review through each lens in turn. Tag each finding with its lens (L1, L2, L3).

### L1: the experienced user

You know the job well and have done it for years with today's tools. For each screen and journey, ask:

- **Information:** is what I want to know shown clearly, or do I have to guess?
- **Buttons:** is the button I want easy to find, and does it take only a few clicks?
- **Core work:** can I do it on one page, or must I jump between pages to finish one task or piece one answer together?
- **Speed:** are there shortcuts for what I do all day, such as keyboard shortcuts, bulk actions, and remembered filters?
- **Comfort:** are the layout and text comfortable to read for a whole working day?

### L2: the least experienced real user

Picture the least experienced person who will really use the app. For most office tools, that is a colleague with basic computer skills who picks up new tools slowly. At first you want to stick with the old way. You will still warm to something new if it is clearly good and easy once you are used to it. Ask:

- How do I feel the first time I open each screen? Scared, lost, or fine?
- What would make me give up and go back to the old tool?
- What would win me over after a week of use?
- Which parts would I want improved first?

### L3: parity with what we use today

Skip this lens if nothing is being replaced. Otherwise:

- Does the app do everything users rely on in the tools it replaces? Use the spec's baseline if there is one.
- If those tools' code is available, read it to check (code and `.env.example` only, never secrets).
- List what is missing, worse, partly there, and better. A gap in core daily work is P1.

## What to judge

1. **Clear at a glance.** Plain title and words, nothing to decode. Labels say what happens ("Send invoice", not "Submit"). Internal terms (ids, enum keys, "draft", "version", system names) never reach the screen. Abbreviations users don't say every day (single-letter grades, team shorthand) are spelled out or explained on hover. Buttons show an icon with a word; icon-only is fine only for universal icons (search, close, more ⋯), and the same action never has a label on one screen and only an icon on another. Numbering people see starts at 1, never 0.
2. **Most-needed information first.** For each screen, name the 3 to 5 things users need most. They fit the first screen on a common office laptop (1366×768) and a desktop (1920×1080), without scrolling or clicking. The rest can sit lower, in tabs, or collapsed. Long pages get sticky headers or section jumps; prefer side panels and tabs over very long pages.
   Wide screens need care too: a table must not spread related columns so far apart that the eye loses the row, and prose and facts must not stretch across a 1920 px screen. Cap the content width or give spare width to the main columns. Column widths follow importance: key text cut short while a mostly empty column takes the space is a finding. A page header holds the title and at most about three actions; a status sentence goes in a meta line under the title.
3. **Steps for frequent work.** Count clicks from the screen where the need comes up. More than 2 clicks for something done many times a day is a finding. So is opening several pages to piece one answer together.
4. **Not overwhelming.** Too many columns, buttons, badges or sections at once; long helper text; similar buttons side by side. Suggest grouping, collapsing, progressive disclosure, or a "More" menu for rare actions. Organise features, never cut what the spec needs.
   Let frequency decide what shows: actions and facts used many times a day stay visible; occasional ones go in a ⋯ menu, a collapsed section or a tab; rare ones go in settings or the full record. Show the right amount, not everything: a packed screen with every action as a button is a finding, and so is a daily action hidden behind ⋯.
   Explanations stay out of the way: a permanent sentence beside a heading belongs in a "?" tooltip unless it changes what people do right now. Explain a repeated thing once, not with the same "?" on every row. Several status notes in one line ("Locked · Draft saves as you type · Claimed by you") become one quiet indicator with details on hover. A summary shows only its non-zero parts ("3 ready", not "0 failed, 3 ready, 0 done").
5. **Size and readability.** Body text at least 14px (15 to 16px for main content), comfortable line height. Numbers and dates in local formats, relative ("3 days ago") where it helps. A date or time says what it refers to (received, interview, sent) when that isn't obvious: "Yesterday" under an interview notice could mean either.
6. **Eye comfort for a full day.** No glare from large pure-white areas or pure black on white; prefer an off-white background and dark grey text that still passes contrast (see 7). No small light-grey text. Paragraph text stays around 60 to 80 characters a line. Avoid large saturated blocks, too many colours at once, and anything that flashes, auto-plays or keeps moving. If there is a dark mode, check it too.
   Keep motion minimal: flag animation that is only decoration. Keep short transitions (about 200ms or less) only where they help, such as a panel opening or a "saved" confirmation. Support `prefers-reduced-motion`, but many people turn it on only to make a slow computer faster (common on Windows 11) and still expect a normal app. In that mode, tone down large movement (slides, zooms, parallax), don't switch everything off. Spinners still spin, progress bars still move, and skeletons and fades still show, or get a simpler version such as a gentle pulse. Turn reduced motion on and walk one journey: a blanket `animation: none` that freezes a spinner, so the app looks stuck, is a finding.
7. **Accessible (WCAG 2.2 AA).** Text contrast at least 4.5:1, large text and control borders at least 3:1. Every action works by keyboard alone, in a sensible Tab order, with a visible focus ring. Click targets at least 24px, 44px preferred (Apple HIG 44pt, Material 48dp), and 44px on phones (check 375px wide if the app is used on phones). The page still works at 200% zoom. Nothing important is shown only on hover. Colour always comes with a text label (colour-blind safe).
8. **Harmony.** The app feels like one product: a small, calm palette with one accent colour (status colours such as success, warning and danger are separate and used only for meaning), a few type sizes and weights with a clear hierarchy, one icon style, and visual weight that matches importance (one primary button per area, not several shouting at once). Layouts sit on a shared grid and feel balanced.
9. **Flow and wayfinding.** I always know where I am: page title and the active menu item match. Related records link to each other in one click. Entry points sit where users look for them, not only in menus. The same action uses the same words and works the same way everywhere. The same kind of value has one format everywhere: dates, money and units, and the words for empty states (not "Not called" on one screen, "Not called yet" on another and "Never" on a third). Things are grouped by what they are about: a setting or section placed on an unrelated page (a product list inside the email settings) is a finding. Move it where users would look, or, if two places really need it, keep one home and link to it from the other.
   Wayfinding beyond the page: each browser tab is titled after what it shows ("Kelvin LAM · App", not the app name on every tab). Navigation may show a small count beside a page with work waiting, only above zero and matching the number shown elsewhere.
10. **Recognition over recall.** Users pick from what is shown rather than remember ids, codes or where something lives. The app remembers recent filters, choices and searches.
11. **Prevent errors.** Sensible defaults, inline validation as users go, and choices that can't work are disabled with a short reason next to them or on hover, not in a sentence elsewhere on the page. Better than a good error message after the fact.
12. **Feedback and control.** Anything that takes over a second shows loading or progress. After an action, say what happened in plain words. Undo for easy mistakes; confirm only destructive actions. Esc closes dialogs, the browser Back button returns to the same filter and scroll position, and leaving with unsaved changes asks first. Errors say what to do next, not what broke. Notifications and feeds group repeats ("2 CV batches ready", not two identical lines) and each one opens the thing it is about. A status that asks for action offers the action next to it (a "Review" button beside "Waiting for review"), not just a coloured word.
13. **Forms.** Labels sit above fields, never placeholder-only. Required and optional are clearly marked. Input survives an error. Fields use the right input type (date picker, number, phone, email). Errors appear next to the field and in a short summary on long forms. One convention for required fields everywhere (not "*" in one form and "(optional)" in another). A field's unit follows the unit chosen beside it. Pickers mark items that are already linked ("Already added"). A choice that belongs to a group shows its group, in the list and once picked: a dropdown that shows only the second-level value ("Vocational Trades") leaves people guessing which branch it sits in. Use group headings in the list and "Group · Value" in the closed box. A long or multi-group list becomes a searchable picker with a group switch, and the same kind of value is picked with the same control everywhere. Dialogs follow one pattern: a short pick in a modal, a longer form in a drawer, with the same footer order and alignment in all of them.
14. **Tables.** Numbers right-aligned, header sticky, columns sortable where it helps, long text truncated with the full value on hover or in a peek, row actions in the same place on every row, bulk actions for repeated work. Tall one-line rows waste space and read flat: use two lines where it helps, the main value on top and a smaller, muted detail below. Empty values ("Never", "None", "Not set") stay quiet, light grey or a dash, so real data stands out. A column that repeats the same value down the list (the date in a list sorted by date) becomes a group header instead, and a column that only repeats the active filter (Status "Active" on every row while filtered to Active) can hide. A handful of items (fewer than about 5) is a simple list, not a table with headers. A column that is empty in every row hides. Values in a list are read-first text that turns into an input on click, not rows of always-open inputs.
   **Toolbars stay still.** Controls never jump to another line because a filter label grew, a date range opened or a count appeared. Big lists use two fixed rows: row 1 holds search, the quick filters and a Filters button; row 2 is a results bar with the count, active filter chips with "Clear all", and the view tools (columns, saved views, export). Only the chips wrap, inside row 2.
   **Filters: a few quick, all in one place.** Keep at most 3 quick filters per list, picked by how often people use them; everything else lives in the Filters panel. The panel also lists the quick ones, in sync, so one place shows every filter, and each active filter shows as a chip, so rows never vanish for an unseen reason. Alike tabs and lists offer the same quick filters. Search modes (advanced or AI search) sit with the search box, not among the filters.
15. **Empty and first-use states.** An empty list says what to do next, with the button to do it inside the empty state (not a second copy of a header button). With nothing in the list and no filter set, the filters hide too.

## Patterns to check every time

- **Read first, edit on demand.** A record page full of input boxes feels like a form to fill in, not a record to read. Show values as calm text with a small **Edit** per section.
- **Put an action wherever the need comes up.** A frequent action that lives in one hidden place is a finding. Offer it on each screen where users are when they need it: list row, working page, record page.
- **Show what the data is for.** Information people set so they can see it later (tags, owner, follow-up) belongs where they look first, not in a side panel.
- **Each fact once per screen.** The same value shown in the header, a summary and a details section (salary, notice, phone) makes the page longer and leaves people unsure which one is current. Show it once where it is read, and edit it in that same place. The same goes for actions: one button per action per screen. System facts (created, updated, ids) sit in a quiet line at the bottom, not among the business facts. When a fact moves to the header, the section it left must not then claim "Nothing filled in yet": say what is shown above and count only what is really empty.
- **Counts agree.** Numbers that describe the same set match everywhere on a screen: tab badge, heading and filter. If they count different things, the words say so.
- **Logs read like a story.** History and activity feeds name the record ("CV · Tony HO", not "CV"), never show raw values (ISO timestamps, keys), hide automatic bookkeeping changes by default, and collapse bursts (four changes in a minute become one line with "show").
- **An empty key fact asks for what fills it.** In a record header, an empty key value is a prompt ("Ask on next call", "Add due date"), not a big dash. Values that can't be right (an impossible age, a date in the future for something past) are flagged for a check, not shown as fact.
- **Waiting time gets a cue once it's stale.** "4 days here" should not look the same at day 1 and day 30: after a set threshold, a calm warning tint (with the words kept) shows what is stuck.
- **Menus put danger last.** In a ⋯ menu, destructive items sit at the bottom after a divider, never between everyday items.
- **Cards leave empty lines out.** A dash keeps columns aligned in a table, but on a card or panel an empty field simply isn't shown.
- **Clean data before showing it.** Text copied from CVs, forms or imports arrives in any shape: ALL CAPS titles, "One-month-notice" next to "1 month", stray spaces. Normalise casing, wording and units for display, and keep the original only where someone needs to check it.
- **Hide what isn't there yet.** Greyed "Later" or "Coming soon" items in menus are dead ends that people click and doubt. Leave them out until they work.
- **Say who did it, how, and from where.** History entries name the person, the action that caused them ("from the invoice form", "manually") and link to the source. Otherwise people can't trust or trace the numbers.
- **A skippable suggestion needs a follow-up.** When a workflow step offers a pre-ticked next step or a nudge, check what happens if the user ignores it. Is there a reminder somewhere? (This is about workflow suggestions. Pre-ticked consent is a dark pattern and always a finding.)
- **Chips, not strings, in moderation.** Facts joined into one line with periods, pipes, slashes or dots ("Senior · Full-time · HK · 3 days ago", "Hot | Jumpy | Blacklisted") are hard to scan. Show status, stage, source and flags as coloured chips, and key facts as labelled values or icons with text. The same chip means the same thing everywhere. But too many badges, icons and colours tire the eyes and add load: use a chip only for what users scan or filter by, keep strong colour for meaning, and leave the rest neutral or plain text. A row with more than 3 or 4 chips, or a screen where everything is a badge, is a finding.
- **No AI slop.** Generic, machine-made look and copy makes the app feel cheap and untrustworthy. Flag decorative gradients, sparkle or emoji icons, an icon on every heading, cards nested in cards, heavy shadows and rounding, and filler copy ("Unlock the power of…", "Seamlessly manage…"). Flag helper text that only repeats the label, and long chatty sentences where a short label would do. Every element and word should earn its place.
- **Not too plain either.** The opposite failure is a screen of text only: same size, same weight, no colour, no icons, no grouping. Nothing stands out, so users don't know where to look, feel overwhelmed and lose focus. Each screen needs one clear focal point (the key fact or the main action), a visible hierarchy (size, weight, spacing, sections), and a few well-chosen chips, icons or accent colour to guide the eye. Aim for calm and guided, not decorated and not bare.
- **Once the big picture is right, the gaps are in the links and the details.** When each screen works on its own, what still feels unpolished is how records connect and whether alike things match. Look for these:
  - **Same thing, same place.** Side panels or previews may each lead with what matters most on their screen, but the blocks they share (name header, contact, status, Open full record, main actions) sit in the same order and look in every one, and none is missing where the others have it. The same goes for column menus and related lists: same column names and order, and shared defaults where the lists are alike.
  - **A record shown inside another acts like the real one.** A related row on a record page (an order on a customer, a task on a project) offers what its own page does: the main actions, the status chip, the preview, a jump to where it lives. A dead row that only links away is a finding.
  - **Two lists that look alike need a reason.** When two screens show nearly the same rows, either align them and give each the other's missing actions, or raise merging them; don't let them drift apart.
  - **Colour is never the only signal.** A tinted row or dot needs words nearby or on hover saying what it means and what it does not cover.
  - **Clickable text looks clickable.** The row's own name stays the text colour and bold; every other clickable value is link colour; all of it underlines on hover and focus, in lists and in panels.
  - **Alike things offer the same choices.** Looking the same is half of consistency; the other half is offering the same options, tools and content. Once people learn one list, they expect every list to work like it, so a gap feels like a bug. For each family of alike components, the common set is present everywhere unless there is a stated reason:
    - Lists: search, the same key filters where the data has them (group, person, date), the filters panel, columns, saved views and export, bulk select with the same bulk actions, the same default page size and the same row menu items.
    - Record pages: the same header facts, tagging and following, menu order and history-type tabs.
    - Pickers and dialogs: search, group switch, "already linked" marks, Esc and the same footer.
    - Words and defaults: the same label, empty wording and default value for the same thing.
    A missing piece is either added or written down as a decision; never left as an accident.
  - Start such a review with an inventory table: rows are the alike screens, columns are the shared blocks, filters, tools, actions and defaults, and each cell records present, position and wording. Fix the gaps from one shared rule in the design docs, not screen by screen from memory.

## Visual consistency and glitches

Small breakage makes the app look unfinished and less trustworthy.

- **Component consistency:** the same component (button, input, chip, card, table row, avatar, icon) has the same height, padding, font size, radius and colour on every screen. Controls side by side share a height and baseline. Alike components for different records (cards, list rows, side panels) share one layout pattern: header, key facts, chips and actions in the same positions and style.
- **One selected look per component type:** every inner nav or side menu shows the current item the same way (background, bar position and shape, radius, weight, size, row height), and hover never hides the selection. The same goes for every segmented control and tab bar. Their headers and scroll areas follow one pattern, with a styled thin scrollbar rather than the browser default. Measure them side by side; they drift one screen at a time.
- **Spacing:** gaps between sections, cards, fields and buttons follow the same scale. No cramped corners next to roomy ones.
- **Width and position:** same-type columns, labels and inputs line up. Primary actions sit in the same place on every screen (for example top right, or bottom of a form). Dialogs and panels keep a consistent width.
- **Glitches:** stretched or squashed badges, clipped text or menus (often inside scrolling tables), overflow and unwanted horizontal scroll (a scrollbar on a table with one or two rows, or a cut-off last column), overlapping layers, layout shift while loading or typing, broken or missing icons and images, colours too faint to see.
- **Details that show care:** drag targets appear only while dragging; short centred text wraps evenly, never leaving one word alone on the last line (`text-wrap: balance`); native date and number inputs follow the browser's language, so give them the app's own format; a block that appears on several steps of one page stays in the same place.
- **Stress it:** long names and numbers, empty values, many items, narrow window, hover, focus and disabled states, loading and error states.

Measure instead of eyeballing: read computed sizes and gaps (for example `getBoundingClientRect` and computed styles) for the same component on two or three screens, and compare.

## The screen users live in

Find the one or two screens where users spend most of their day (often while on the phone or with a customer) and give them extra attention:

- Whatever helps them work (a script, a checklist, reference info) must never cover or crowd the main input.
- Nothing jumps or reflows while they type.
- A long form is grouped into a few titled sections in the order users think. Pre-filled values show as calm read-only text with a small edit. What is still missing is obvious; finished sections collapse.
- Save and the "what's left" summary stay in view.
- Nothing required is dropped. Make it feel light: bigger text, short labels, chips instead of sentences, progressive disclosure for the rest.

## How to run a review

1. Read the DESIGN.md if there is one, the spec, UI and workflow docs, and any mockup for intent. Judge screens against the project's own design rules first; for building or changing the design system itself, use simple-design.
2. Run the app and sign in with a test account from the project's seed or example config, on a dev or test environment only. Never use anyone's personal account or production. If the app can't run, review from the code, mockup or screenshots, and say so in the report.
3. Walk real journeys end to end, not pages in isolation. Pick the 4 to 6 most frequent ones, such as "start of day: what do I need to do?", "add a new record", "find something", and the core daily task.
4. Take screenshots at 1366×768 and 1920×1080. Note anything below the fold that should not be.
5. Measure what you can: computed font sizes, contrast ratios, component sizes and gaps, clicks per task, columns and buttons per screen. Try one journey with the keyboard only, and one with reduced motion on.
6. For a polish round, also walk the cross-links: from each record, open every other record it shows and note missing links, missing actions and the same block shown differently.

## Rules

- Judge from the persona, not from your own comfort with software.
- Every finding names a concrete screen and a concrete fix. Drop vague taste notes.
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

Also list what already works well, so it is kept.

Keep the report concise and readable for the same audience. Save it as `docs/ux-review-<date>.md` unless the project has another place for reviews. Keep it out of git if the screenshots show real data. Offer to turn agreed P1 and P2 items into fixes.
