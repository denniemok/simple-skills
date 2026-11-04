# Simple UX review: validation cases

How to gather evidence. The checklist and patterns say what good looks like; these cases say how to prove it. Read the rows that apply for a quick check, and all rows for a full round. Where the project has its own design rules, they set the limits. Mark a case "not tested" rather than inferring a pass.

| Test | Evidence to collect |
|---|---|
| First look on a populated screen | The user's next decision; essential facts found without hunting; competing headings and actions |
| Information retained | Where each moved or folded fact now lives; why a meaningful unknown or zero stays visible |
| Repeated daily action | Clicks from where the need comes up, before and after; no need to remember something across tabs |
| Long values and many records | Shots at 1366 × 768 and 1920 × 1080; readable names, related columns close together, row count and scroll boundaries |
| Complete records as well as empty ones | A record with every field filled: a fixed limit on facts must not push out something needed for this task |
| Missing, conflicting and stale data | Unknown versus zero; source and verified status; an exception that carries its next action |
| Sibling pages and controls | Inventory of labels, choices, defaults, actions, clearing, selected and hover states, errors and loading states |
| Same control, every entry point | Open one action from each entry point: same component, same result, same words |
| Same relationship, every view | Every place one relationship shows (a linked record in a list, a panel, a record tab): same detail and same actions |
| Pickers in a page and in a dialog | Arrow keys, type to search, Enter, Escape, Tab, focus returned; long choices; clipping at the screen edge; disabled, required and error states |
| Picker dismissal | Press the open field again; pick an option; press blank space or another control; switch by keyboard and touch. Escape closes only the top picker and leaves its parent panel open |
| Nested popup position | Measure trigger and popup boxes; scroll and reopen; screen edges; clipping by a dialog or panel. Check the real hit target, not only that it is visible |
| Same filter in a toolbar and a panel | Same values, default and clear behaviour. The closed field names its purpose only where no label sits beside it; no popup title that repeats the trigger |
| Control widths | Measure sibling inputs including their wrappers, with short and long placeholders. Shrinking one control must not resize shared ones elsewhere |
| Columns and saved layouts | Label → row data → renderer → sort and export: duplicates, useful choices missing, hidden defaults. Saved views still restore after a column is renamed or merged |
| Scroll through states | Empty → results → sideways scroll, twice, not only a freshly loaded page; sticky headings stay above the content; the page starts at the same place when switching sibling tabs |
| Space above a list | Rows of controls above the table header, and pixels from the top bar to the header; how many data rows show at 1366 × 768 |
| Date-filtered lists | Default, Any, a one-sided range, the end date included, reversed dates, Clear, paging reset. Check the request and the count, not only the chips |
| Related lists in a panel | At 0, 3, 5 and overflow records: expand and collapse, honest counts ("Show all (5)" must not be a data cap), header link even below the cap, state reset after changing record |
| Side panels | Focus moves in on open, Tab stays inside, Esc or Close returns focus to the row. No write happens on open. Facts suit the task of the screen it opened from |
| Tooltip usefulness | Hover a value shown in full (a formatted phone must not repeat as its raw form), a clipped value and a real hint. Esc with a pending or visible tooltip must not eat the Esc meant for a menu |
| Alignment | Measure boxes, not declared CSS: centre the name and first detail line against the avatar, not the whole block; check with long names and missing facts |
| Overflow | `truncate` on a child doesn't stop overflow when an ancestor grid keeps its minimum content width: inspect the whole containment chain and keep actions in view |
| Permanent error timing | Time from opening the screen to a 4xx message; no retry spinner on an error that can't recover |
| Counts and count links | Tab badge, heading, filter and pager agree; each count link opens the set it counted |
| Backward moves and discarded work | One record per round: summaries, key dates and "next" stay true after a move back, an undo or a discarded draft |
| Real-data noise | After a real-data load: warnings, to-dos and badges raised only by imported history |
| Skippable suggestions | Untick or ignore each nudge, and find the follow-up that catches it |
| Save, undo and resume | Truthful feedback, every related block refreshed, dates and reports restored, an open draft resumed |
| Editing during autosave | Delay a version-checked save, edit again while it is pending, then toggle something fast. Inspect the versions sent, the final draft and Retry |
| Edit, error and close | Entered data kept; inline errors and recovery; correct units; unsaved-change warning |
| Small dialog over a parent | Dismiss by × and by Escape: focus returns and nothing submits |
| Switching views keeps your place | Zoom and scroll a document or notes, switch steps or tabs, and come back: same page and passage; the selected record has not changed |
| Embedded previews and themes | Open a PDF or preview with the app light and the OS dark; check checkboxes and scrollbars in both |
| Cross-links and return | Same-tab navigation, Ctrl+click and Back keep the context |
| Empty versus filtered empty | The right next action; Clear filters when a filter caused it; no duplicate buttons |
| Keyboard and 200% zoom | Reachability, visible focus, skip link, traps, clipped or missing actions |
| Reduced motion and loading | Progress still recognisable; no layout jump, duplicate loading treatment or frozen indicator |
| Visual comfort | Computed font sizes, contrast, target sizes, prose width; sibling controls measured side by side |
| UI text | Labels and hints short: a hint one line, a dialog intro two lines; no full stop at the end of a label or tooltip |

## Say what kind of evidence it is

Separate simulated data, browser observations, source-only findings and live workflow checks. Don't report viewport emulation as real browser zoom, or a mocked save as proof that data persisted. A passing selection test doesn't prove correct position: a displaced popup can still work. Dated examples in a project's notes describe past findings, so reproduce a case before reporting it as current.
