from pathlib import Path
import yaml

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text()
skills = sorted(root.glob("skills/**/SKILL.md"))
if not skills:
    raise SystemExit("No skills found")
for path in skills:
    rel = path.relative_to(root)
    start, header, body = path.read_text().split("---", 2)
    data = yaml.safe_load(header)
    name = path.parent.name
    if start or len(rel.parts) != 4 or not name.startswith("am-") or data.get("name") != name:
        raise SystemExit(f"Invalid skill path or name: {rel}")
    if not str(data.get("description") or "").strip() or not body.strip() or f"]({rel})" not in readme:
        raise SystemExit(f"Missing description, instructions or catalog link: {rel}")
    manual = data.get("disable-model-invocation", False)
    if not isinstance(manual, bool):
        raise SystemExit(f"Expected boolean invocation flag: {rel}")
    if manual:
        config = yaml.safe_load((path.parent / "agents/openai.yaml").read_text())
        if config["policy"]["allow_implicit_invocation"] is not False:
            raise SystemExit(f"Codex implicit invocation enabled: {rel}")
    print(f"OK: {rel}")
