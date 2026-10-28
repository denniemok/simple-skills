# Simple UX review: patterns

Patterns to check on every screen, plus visual consistency and the screen users live in.

## Patterns

- **Read first, edit on demand.** A record page full of input boxes feels like a form to fill in, not a record to read. Show values as calm text with a small **Edit** per section.
- **Put an action wherever the need comes up.** A frequent action that lives in one hidden place is a finding. Offer it on each screen where users are when they need it: list row, working page, record page.
- **Show what the data is for.** Information people set so they can see it later (tags, owner, follow-up) belongs where they look first, not in a side panel.
- **Each fact once per screen.** The same value shown in the header, a summary and a details section (salary, notice, phone) makes the page longer and leaves people unsure which one is current. Show it once where it is read, and edit it in that same place. The same goes for actions: one button per action per screen. System facts (created, updated, ids) sit in a quiet line at the bottom, not among the business facts. When a fact moves to the header, the section it left must not then claim "Nothing filled in yet": say what is shown above and count only what is really empty.
- **Counts agree.** Numbers that describe the same set match everywhere on a screen: tab badge, heading and filter. If they count different things, the words say so. Across a journey too: a link from a count lands on exactly the set it counted, with the same filters.
- **Logs read like a story.** History and activity feeds name the record ("CV · Tony HO", not "CV"), never show raw values (ISO timestamps, keys), hide automatic bookkeeping changes by default, and collapse bursts (four changes in a minute become one line with "show"). An undo reads as one plain line with the person ("Undone by Claude Test"), or the move and its undo fold together; never "by Undo".
- **An empty key fact asks for what fills it.** In a record header, an empty key value is a prompt ("Ask on next call", "Add due date"), not a big dash. Values that can't be right (an impossible age, a date in the future for something past) are flagged for a check, not shown as fact.
- **Waiting time gets a cue once it's stale.** "4 days here" should not look the same at day 1 and day 30: after a set threshold, a calm warning tint (with the words kept) shows what is stuck.
- **Menus put danger last.** In a ⋯ menu, destructive items sit at the bottom after a divider, never between everyday items. Nor is a destructive action a header button beside the main action.
- **Cards leave empty lines out.** A dash keeps columns aligned in a table, but on a card or panel an empty field simply isn't shown.
- **Clean data before showing it.** Text copied from CVs, forms or imports arrives in any shape: ALL CAPS titles, "One-month-notice" next to "1 month", stray spaces. Normalise casing, wording and units for display, and keep the original only where someone needs to check it.
- **Hide what isn't there yet.** Greyed "Later" or "Coming soon" items in menus are dead ends that people click and doubt. Leave them out until they work.
- **A warning only when there is something to do.** A banner that says nothing changed is noise, and imported history must not ask people to act on it. A real difference is one quiet line where people look, not a full-width box. Re-check every screen once real data is loaded: imported values show noise that the seed data hid (titles with prefixes, logos as photos, the same value in every row).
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
  - **Clickable text looks clickable, on every screen.** The row's or page's own name stays the text colour and bold; every other clickable value is link colour; all of it underlines on hover and focus. This holds everywhere, not only in lists and panels: page headers, breadcrumbs, contact rows (phone, email, chat links) and cards. Set it once app-wide so a new screen can't miss it, and check that link colour is clearly apart from body text: a dark link colour next to dark text reads as plain text unless it underlines. Small text buttons beside a link (Copy) look like buttons, not like grey labels. Steps in a stepper follow the same rule: steps you can click look like tabs or buttons, with a hover background and a pointer; steps you can't click look plainly like progress.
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
- **One selected look per component type:** every inner nav or side menu shows the current item the same way (background, bar position and shape, radius, weight, size, row height), and hover never hides the selection. The same goes for every segmented control and tab bar. Their headers and scroll areas follow one pattern, with a styled thin scrollbar rather than the browser default. Measure them side by side; they drift one screen at a time. Tab counts behave the same everywhere: on every tab or on none. Controls side by side in a toolbar share one height.
- **Spacing:** gaps between sections, cards, fields and buttons follow the same scale. No cramped corners next to roomy ones.
- **Width and position:** same-type columns, labels and inputs line up. Primary actions sit in the same place on every screen (for example top right, or bottom of a form). Dialogs and panels keep a consistent width.
- **Glitches:** stretched or squashed badges, clipped text or menus (often inside scrolling tables), overflow and unwanted horizontal scroll (a scrollbar on a table with one or two rows, or a cut-off last column), overlapping layers, layout shift while loading or typing, broken or missing icons and images, colours too faint to see, toasts that cover a sticky action bar, a summary or an open dialog.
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

