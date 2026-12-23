# Working in Studio 201

This repo is the source for my AI agent setup. `README.md` has the layout and how `./sync` installs it.

- Edit `global/AGENTS.md`, never the installed files under `~/.claude`, `~/.codex`, `~/.gemini`, or `~/.grok`. Those point back here.
- Keep `global/AGENTS.md` under 200 lines and 24,000 bytes. Antigravity truncates a longer file, and every tool follows a long file less reliably.
- Add a rule only when an agent got something wrong without it. Remove a rule that no longer changes behavior.
- Base every rule on research and a test. Never adopt a convention because one of my existing projects uses it. If my existing way turns out best, say why.
- After changing a skill, verify it: run a plain prompt in a scratch repo and confirm the skill loads and the behavior changed.
- `global/AGENTS.md` covers writing only: replies, summaries, plans, docs. Rules for code, commit messages, and PR descriptions go in skills.
- Write `global/AGENTS.md` and every skill so they work in all four tools.
- A skill is `skills/<name>/SKILL.md`. Its frontmatter holds only `name` and `description`, the two keys all four tools read. The name matches the folder. Run `./sync` after adding, renaming, or removing one.
- A skill's description is written in third person and says what the skill covers, when to use it, and when not to. That description is what makes the skill load on its own.
- Keep it lean. Add a skill, script, option, or reference file only when a real task needs it. Prefer one short `SKILL.md` over a folder of parts.
- `global/AGENTS.md` and the skills must follow the writing rules they set.
