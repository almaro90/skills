# Maintaining AM Skills

- Add a skill for an observed need, not a hypothetical workflow. Prefer a small change to an existing skill when the user intent is the same.
- Keep each English skill in `skills/<category>/am-<name>/SKILL.md`. Link it from the README under its category and invocation type.
- For manual entry points, disable model invocation in frontmatter and implicit invocation in `agents/openai.yaml`. Keep instructions independent of the launcher. Use the surrounding request rather than a host-specific argument placeholder.
- Keep installation and compatibility notes in the README. Check discovery separately from actual execution; document any host limits.
- Run `python3 scripts/check.py` with PyYAML installed. Test a representative invocation when changing behavior. Validate metadata and links, not exact prose.
