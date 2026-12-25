# Skills

Personal agent skills for explicit use.

## [am-do](skills/am-do/SKILL.md)

Delegate a task from investigation through verification. Small fixes stay small; larger tasks can use parallel agents when useful.

### Claude Code

From the repository root, copy the skill into a new personal skill directory:

```sh
mkdir -p ~/.claude/skills && cp -RTn skills/am-do ~/.claude/skills/am-do
```

In a new session, try:

```text
/am-do Fix the toolbar contrast in the dark theme.
/am-do Implement the approach we agreed on and verify the checkout flow.
```

Claude Code's [manual invocation setting](https://code.claude.com/docs/en/skills) prevents automatic selection. Other hosts may ignore that setting or handle arguments differently. Check their invocation controls before installing.
