# AM Skills

Small, explicit tools for delegating work. The workflow lives in one Markdown file; each agent handles invocation.

## Engineering · user-invoked

| Skill | Purpose |
| --- | --- |
| [am-do](skills/engineering/am-do/SKILL.md) | Take a task through implementation and verification. Keep small fixes small; split complex work when useful. |

## Install on Linux

Clone once into a permanent location. Run the link commands for the agents you use. They refuse to overwrite existing files; inspect any conflicts rather than forcing replacement.

```sh
git clone https://github.com/almaro90/skills.git am-skills
cd am-skills
src="$PWD/skills/engineering/am-do"
mkdir -p ~/.claude/skills ~/.agents/skills ~/.config/opencode/commands
# Claude Code
ln -sT "$src" ~/.claude/skills/am-do
# Codex
ln -sT "$src" ~/.agents/skills/am-do
# OpenCode
ln -sT "$src/SKILL.md" ~/.config/opencode/commands/am-do.md
```

Keep the clone in place. Update with `git pull --ff-only` inside it and open a fresh session.

## Use

| Agent | Example | Manual invocation |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/am-do Fix the toolbar contrast in dark mode.` | `disable-model-invocation: true` disables model selection. |
| [Codex](https://developers.openai.com/codex/skills/) | `$am-do Implement the agreed checkout flow.` | Select the skill via `$`; `agents/openai.yaml` disables implicit invocation. |
| [OpenCode](https://opencode.ai/docs/commands/) | `/am-do Fix the date filter and check both boundaries.` | A command reads the same file directly. See the discovery caveat below. |

**Herdr:** use the syntax of the agent running in that terminal. Install on the machine and account running the agent, including for remote sessions. Herdr needs no separate copy for terminal use.

**OpenCode discovery:** OpenCode can also scan Claude and Codex skill folders. [Current versions](https://opencode.ai/docs/skills/) hide flagged skills from automatic suggestions, but an agent can still load a known ID. For stricter isolation, merge `"am-do": "deny"` into `permission.skill` in your OpenCode config. The independent command does not need the skill tool. Do not rely on the flag alone on older versions.

To smoke-test, ask for a read-only summary of this README using the appropriate prefix. Without a task, the skill should ask for one rather than invent work.
