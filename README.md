# Simple Skills

A small set of essential agent skills, kept simple on purpose.

Each skill is short, concise, and does one job. No long checklists, no over-engineering. If a skill can be shorter, it should be.

## Vision

- Essential only: provide the skills people actually need, nothing more.
- General purpose: a common library for all kinds of tasks and projects, mainly software engineering. Every skill works as is in any repo, with no company or project-specific content.
- Variants live in the project: if a repo needs a different flavour, copy the skill into that repo's skills folder (such as `.claude/skills/`) and change it there. Give it a new name so it does not clash with the global one.
- Simple over complete: a skill can run to thousands of lines, but that defeats the purpose. Short instructions are easier to read, maintain, and follow.
- Minimal formatting: plain headings, short lists, and small tables. Bold and decoration only when they help the agent get a better result. This keeps every skill easy to read for humans, and clear structure is what the agent relies on anyway.

## Skills

| Skill | Purpose | Manual only |
|-------|---------|:-----------:|
| `simple-check` | Pre-ship evaluation of code changes | No |
| `simple-debug` | Find serious bugs before ship | No |
| `simple-code-review` | Review quality, security, and maintainability | Yes |
| `simple-design` | Set up or follow a DESIGN.md and code tokens, with UI craft rules for building screens | No |
| `simple-refactor` | Minimal refactor, remove redundancy (DRY) | No |
| `simple-full-refactor` | Whole-repo refactor, plus leftover and unused file cleanup | Yes |
| `simple-restructure` | Group files into domain folders, no logic changes | Yes |
| `simple-commit` | Conventional commits, split into atomic commits when needed, with a secrets and junk-file check | No |
| `simple-text` | Clean up text formatting and punctuation | No |
| `simple-cloudflare` | Guided Cloudflare setup: DNS, SSL, caching, headers, email anti-spoofing | No |
| `simple-supabase` | Guided Supabase setup: schema, RLS, keys, auth | No |
| `simple-launch` | Pre-launch checklist: secrets sweep, metadata, SEO, performance | Yes |
| `simple-release` | Version bump, changelog, and git tag | Yes |
| `simple-readme` | Write or update a developer-focused README | No |
| `simple-pdf-export` | Export HTML, Markdown, images, or an oversized PDF to a small, clean PDF | No |
| `simple-chinese` | Natural, concise written Chinese with Hong Kong wording for docs and UI copy | No |
| `simple-cantonese` | Natural Hong Kong spoken Cantonese copy | No |

### Why some skills are manual only

Manual only skills set `disable-model-invocation: true`, so the agent never runs them on its own. You call them by name, such as `/simple-release`.

| Skill | Why |
|-------|-----|
| `simple-restructure` | Moves many files |
| `simple-release` | Bumps the version and creates tags |
| `simple-launch` | Scans the whole repo and the build output |
| `simple-full-refactor` | Edits the whole repo and deletes unused files |
| `simple-code-review` | A broad review that overlaps built-in review commands, so you pick the moment |

All other skills load automatically when the task matches. Other skills rely on this: the language skills run `simple-text`. To change a skill, add or remove `disable-model-invocation: true` in its `SKILL.md` frontmatter.

### No AI attribution

`simple-commit` and `simple-release` never add `Co-Authored-By`, "Generated with", or other AI attribution to commits, even when your agent's default says to. This keeps the history clean. If you want the attribution, remove that rule from each skill.

## Requirements

- An agent that supports the `SKILL.md` format: **Claude Code**, **Cursor**, or **Codex**
- **Node.js 18+**, only for the `npx` install
- For `simple-pdf-export` only: Node with `playwright`, and Python with `pymupdf` and `Pillow`

## Quick Setup

### 1. Install with npx

```bash
npx skills add denniemok/simple-skills
```

Pick your agent when prompted. To install a single skill:

```bash
npx skills add denniemok/simple-skills --skill simple-check
```

### 2. Install manually

Clone the repo and copy the skill folders you want into your agent's skills directory.

```bash
git clone https://github.com/denniemok/simple-skills.git
```

| Agent | Global (all projects) | Project only |
|-------|-----------------------|--------------|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |
| Codex | `~/.codex/skills/` | `.agents/skills/` |

Example for Claude Code:

```bash
cp -r simple-skills/simple-check ~/.claude/skills/
```

Each skill is a folder containing a `SKILL.md`, so copy the whole folder.

### 3. Use

- Manual skills: type the skill name as a command, such as `/simple-check`
- Auto skills: the agent picks them up when the task matches

## Structure

```
simple-skills/
├── simple-check/                  # Pre-ship evaluation
├── simple-debug/                  # Serious bug hunt
├── simple-code-review/            # Code review
├── simple-design/                 # Design system and DESIGN.md
├── simple-refactor/               # Minimal DRY refactor
├── simple-full-refactor/          # Whole-repo refactor and cleanup
├── simple-restructure/            # Domain-based file layout
├── simple-commit/                 # Commit message and git flow
├── simple-text/                   # Text formatting cleanup
├── simple-cloudflare/             # Cloudflare setup guide
├── simple-supabase/               # Supabase setup guide
├── simple-launch/                 # Pre-launch checklist
├── simple-release/                # Release and changelog
├── simple-readme/                 # README writer
│   ├── SKILL.md
│   └── template.md                # README skeleton
├── simple-pdf-export/             # PDF export and compression
│   ├── SKILL.md
│   └── scripts/                   # Render, inspect, clean, and diff helpers
├── simple-chinese/                # Written Chinese
├── simple-cantonese/              # Spoken Cantonese
├── LICENSE
└── README.md
```

Every skill folder holds a `SKILL.md` (frontmatter plus instructions).
