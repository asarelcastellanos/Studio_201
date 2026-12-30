# Studio 201

One source for how my AI agents behave. Edit it here and Claude Code, Codex, Antigravity, and Grok Build all pick it up.

## How it reaches each tool

```
global/AGENTS.md --+-- import ---> ~/.claude/CLAUDE.md       Claude Code
                   +-- symlink --> ~/.codex/AGENTS.md        Codex
                   +-- symlink --> ~/.gemini/AGENTS.md       Antigravity (agy)
                   +-- symlink --> ~/.grok/AGENTS.md         Grok Build

skills/<name>/ ----+-- symlink --> ~/.claude/skills/<name>   Claude Code
                   +-- symlink --> ~/.agents/skills/<name>   Codex, Antigravity, Grok Build
```

The installed files point back into this repo, so there is no copy to drift.

## When to run `./sync`

| You changed | Do |
|---|---|
| Text in `global/AGENTS.md` or inside an existing skill | Nothing. Each tool reads it on its next session. |
| Added, renamed, or removed a skill | `./sync` |
| Moved this repo, or cloned it on a new machine | `./sync` |

`./sync --dry-run` shows what would change. Anything `./sync` would overwrite is moved to `.backups/` first.

## Layout

| Path | Holds |
|---|---|
| `global/AGENTS.md` | Writing preferences for every agent, in every project |
| `skills/writing-code/` | Code and code comments |
| `skills/web-design/` | Visual design of web pages and components |
| `skills/web-accessibility/` | WCAG 2.2 AA rules and how to check them |
| `skills/web-performance/` | Core Web Vitals and the Lighthouse check |
| `skills/web-seo/` | Search metadata, link previews, and structured data |
| `skills/web-motion/` | Animation timing, easing, and reduced motion |
| `skills/share-cards/` | Images made to be shared, and their share, copy, and save buttons |
| `skills/browser-check/` | How to open, view, and use a page in a browser |
| `sync` | The installer |
| `AGENTS.md` | Instructions for agents editing this repo |

## Grok Build needs one manual step

The Grok Build desktop app takes global rules from its settings, not from a file. Add this once under Customize, then Rules:

```
At the start of every conversation, read ~/.grok/AGENTS.md and follow it.
```

Skills need no manual step.
