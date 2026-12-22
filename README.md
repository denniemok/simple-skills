# Simple Skills

A small set of essential agent skills, kept simple on purpose.

Each skill is short, concise, and does one job. No long checklists, no over-engineering. If a skill can be shorter, it should be.

## Vision

- Essential only: the skills people actually need, nothing more.
- General purpose: works as is in any repo, mainly for software engineering. No company or project-specific content.
- Simple over complete: short instructions are easier to read, maintain, and follow.
- Minimal formatting: plain headings, short lists, and small tables.
- Variants live in the project: if a repo needs a different flavour, copy the skill into that repo's skills folder and give it a new name, so it does not clash with the global one.

## Skills

| Skill | Purpose | Manual only |
|-------|---------|:-----------:|
| `simple-check` | Pre-ship evaluation of code changes | No |
| `simple-debug` | Find serious bugs before ship | No |
| `simple-code-review` | Review quality, security, and maintainability | Yes |
| `simple-design` | Set up or follow a DESIGN.md and code tokens, with UI craft rules for building screens | No |
| `simple-refactor` | Minimal refactor, remove redundancy (DRY). Changed files by default, the whole repo with unused file cleanup when asked | No |
| `simple-restructure` | Group files into domain folders, no logic changes | Yes |
| `simple-commit` | Conventional commits, split into atomic commits when needed, with a secrets and junk-file check | No |
| `simple-text` | Clean up text formatting, punctuation, and AI filler in English prose | No |
| `simple-cloudflare` | Guided Cloudflare setup: DNS, SSL, caching, headers, email anti-spoofing | No |
| `simple-supabase` | Guided Supabase setup: schema, RLS, keys, auth | No |
| `simple-launch` | Pre-launch checklist: secrets sweep, metadata, SEO, performance | Yes |
| `simple-release` | Version bump, changelog, and git tag | Yes |
| `simple-readme` | Write or update a developer-focused README | No |
| `simple-pdf-export` | Export HTML, Markdown, images, or an oversized PDF to a small, clean PDF | No |
| `simple-chinese` | Natural, concise written Chinese with Hong Kong wording for docs and UI copy | No |
| `simple-cantonese` | Natural Hong Kong spoken Cantonese copy | No |

### Manual only

Some skills move many files, create tags, or scan the whole repo, so you pick the moment. They run only when you call them by name, such as `/simple-release`.

This is set by `disable-model-invocation: true` in `SKILL.md`, and by `agents/openai.yaml` for Codex. To change a skill, edit both.

### No AI attribution

`simple-commit` and `simple-release` never add `Co-Authored-By`, "Generated with", or other AI attribution to commits, even when your agent does so by default. If you want it, remove that rule from each skill.

## Requirements

- **Claude Code**, **Codex**, **Grok Build** (formerly Cursor), **Antigravity**, or another agent that supports `SKILL.md`
- **Node.js 18+**, only for the `npx` install
- For `simple-pdf-export` only: Node with `playwright`, and Python with `pymupdf` and `Pillow`

## Install

Pick one way.

### Inside the app

Paste this into your agent's chat:

```text
Install the skills from https://github.com/denniemok/simple-skills into my global skills folder. Copy each simple-* folder whole.
```

To get only some of them, name the ones you want. In Codex, start the message with `$skill-installer`.

### With npx

```bash
npx skills add denniemok/simple-skills -g
```

Choose the skills and your agent when asked. Leave out `-g` to install for the current project only. To update later, run `npx skills update -g`.

### By hand

Clone the repo, then copy the skill folders you want into your agent's skills folder.

```bash
git clone https://github.com/denniemok/simple-skills.git
mkdir -p ~/.claude/skills
cp -r simple-skills/simple-* ~/.claude/skills/
```

| Agent | All projects | One project |
|-------|--------------|-------------|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Grok Build | `~/.agents/skills/` | `.agents/skills/` |
| Antigravity | `~/.gemini/config/skills/` | `.agents/skills/` |

Grok Build also still reads the old `~/.cursor/skills/` folder.

## Use

Just describe the task, and the agent picks the matching skill. To run one yourself, type `/simple-check`, or `$simple-check` in Codex.
