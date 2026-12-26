#!/usr/bin/env python3
"""Check the whole repo. CI runs this file, and you can run it before a PR.

Usage: python3 scripts/validate.py

It needs no network and no AdFlex account. With PyYAML installed it also
parses the frontmatter as real YAML, the way agents do (CI always does).
"""
import datetime
import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sync_shared  # noqa: E402

ROOT = sync_shared.ROOT
errors: list[str] = []
warnings: list[str] = []


def rel(p: pathlib.Path) -> str:
    return str(p.relative_to(ROOT))


def err(path, msg: str) -> None:
    errors.append(f"{rel(path) if isinstance(path, pathlib.Path) else path}: {msg}")


def read(p: pathlib.Path) -> str:
    return p.read_text(encoding="utf-8")


SKILL_DIRS = sorted(d for d in ROOT.glob("adflex-*") if d.is_dir())
SKILLS = [d.name for d in SKILL_DIRS]
VERSION = read(ROOT / "VERSION").strip()


def frontmatter(path: pathlib.Path) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", read(path), re.DOTALL)
    if not m:
        err(path, "no YAML frontmatter")
        return {}
    block = m.group(1)
    try:
        import yaml
        try:
            return yaml.safe_load(block) or {}
        except yaml.YAMLError as e:
            err(path, f"frontmatter is not valid YAML: {e}")
            return {}
    except ImportError:
        pass
    out: dict = {}
    key = None
    for line in block.split("\n"):
        top = re.match(r"^([a-z-]+):\s*(.*)$", line)
        if top:
            key = top.group(1)
            out[key] = "" if top.group(2) == "|" else top.group(2).strip("\"'")
        elif key:
            out[key] += line.strip() + "\n"
    return out


def check_frontmatter() -> None:
    for d in SKILL_DIRS:
        md = d / "SKILL.md"
        if not md.is_file():
            err(md, "missing")
            continue
        fm = frontmatter(md)
        desc = str(fm.get("description", ""))
        flat = " ".join(desc.split())
        if fm.get("name") != d.name:
            err(md, f"name '{fm.get('name')}' is not the folder name")
        if str(fm.get("version")) != VERSION:
            err(md, f"version {fm.get('version')} is not VERSION {VERSION}")
        if len(desc) > 1024:
            err(md, f"description is {len(desc)} characters, the limit is 1024")
        for needed in ("Use when", "NOT for"):
            if needed not in flat:
                err(md, f"description has no '{needed}'")
        if "allowed-tools" in fm:
            err(md, "allowed-tools gives a public skill permission without asking; remove it")
        lines = read(md).count("\n")
        if lines > 300:
            warnings.append(f"{rel(md)}: {lines} lines, aim for under 300")


def check_shape() -> None:
    """Every skill keeps the parts that hold an agent to the plan."""
    for d in SKILL_DIRS:
        text = read(d / "SKILL.md")
        at = -1
        for part in ("## Locked rules", "## Steps", "## If this happens", "## Tools", "## Files"):
            found = text.find("\n" + part + "\n")
            if found < 0:
                err(d / "SKILL.md", f"has no '{part}' section")
            elif found < at:
                err(d / "SKILL.md", f"'{part}' is in the wrong place")
            else:
                at = found


def check_manifests() -> None:
    market = json.loads(read(ROOT / ".claude-plugin/marketplace.json"))["plugins"][0]
    if market["version"] != VERSION:
        err(".claude-plugin/marketplace.json", f"version is not {VERSION}")
    listed = [s.removeprefix("./").rstrip("/") for s in market["skills"]]
    if sorted(listed) != SKILLS:
        err(".claude-plugin/marketplace.json", f"skills list differs from the folders: {sorted(set(listed) ^ set(SKILLS))}")
    for f in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".cursor-plugin/plugin.json"):
        if json.loads(read(ROOT / f))["version"] != VERSION:
            err(f, f"version is not {VERSION}")
    if f"version-{VERSION}-" not in read(ROOT / "README.md"):
        err("README.md", "the version badge is old")
    if f"skills-{len(SKILLS)}-" not in read(ROOT / "README.md"):
        err("README.md", "the skills badge has the wrong number")
    url = json.loads(read(ROOT / ".mcp.json"))["mcpServers"]["adflex"]["url"]
    if not url.startswith("https://"):
        err(".mcp.json", "the connector address must use https")


def check_lists() -> None:
    for name in SKILLS:
        for f in ("README.md", "CLAUDE.md", "evals/scenarios.md", ".github/ISSUE_TEMPLATE/bug_report.md"):
            if name not in read(ROOT / f):
                err(f, f"{name} is not mentioned")
    files = [ROOT / "setup", *ROOT.glob("*.md"), *ROOT.glob("evals/*"), *ROOT.glob("adflex-*/**/*.md")]
    known = set(SKILLS) | {"adflex-skills"}
    for f in files:
        for name in set(re.findall(r"\badflex-[a-z]+(?:-[a-z]+)*\b", read(f))):
            if name not in known and name != "adflex-ai":
                err(f, f"unknown skill '{name}'")


def check_references() -> None:
    for d in SKILL_DIRS:
        md = d / "SKILL.md"
        text = read(md)
        for ref in sorted(set(re.findall(r"references/[\w./-]+\.md", text))):
            if not (d / ref).is_file():
                err(md, f"links to {ref}, which doesn't exist")
        for f in sorted(d.glob("references/*.md")):
            if f.name not in text:
                err(f, "not linked from SKILL.md")
        for f in [md, *d.glob("references/*.md")]:
            if re.search(r"(^|[^./])\.\./", read(f), re.MULTILINE):
                err(f, "uses ../ ; each skill must work on its own")
        for s in d.glob("scripts/*.py"):
            if s.name not in text:
                err(s, "not mentioned in SKILL.md")


def check_names() -> None:
    """Every tool, model and Workflow step named in the docs must be real."""
    cat = json.loads(read(ROOT / "shared/catalog.json"))
    tools = set(cat["tools"])
    models = {m for group in cat["models"].values() for m in group}
    nodes = set(cat["workflow_nodes"])
    verbs = {t.split("_")[0] for t in tools} | {"generate", "create", "update", "delete", "save"}
    # Parameters and task types that look like a tool name.
    fields = {
        "attach_brand_logo", "create_from_scratch", "edit_existing", "enhance_audio", "generate_audio",
    }
    families = {re.split(r"[-_]\d|[-_]v\d", m)[0] for m in models}
    docs = [*ROOT.glob("*.md"), *ROOT.glob("evals/*"), *ROOT.glob("shared/*.md"), *ROOT.glob("adflex-*/**/*.md")]
    used: set[str] = set()
    for f in docs:
        for token in set(re.findall(r"`([^`\n]+)`", read(f))):
            for word in re.findall(r"[A-Za-z][\w.-]*", token):
                if word in tools:
                    used.add(word)
                    continue
                if "_" in word and word.split("_")[0] in verbs and word not in fields and word not in models:
                    err(f, f"'{word}' is not an AdFlex tool")
                elif any(re.match(rf"{re.escape(x)}[-_]v?\d", word) for x in families) and word not in models:
                    err(f, f"'{word}' is not an AdFlex model")
                elif re.match(r"^(input|image|video|audio|text|output)\.[a-z-]+$", word) and word not in nodes:
                    err(f, f"'{word}' is not a Workflow step")
    unused = tools - used
    if unused:
        warnings.append(f"tools no skill mentions: {', '.join(sorted(unused))}")


def check_guide() -> None:
    for s in sync_shared.stale():
        err(sync_shared.target(s), "differs from shared/best-models.md; run python3 scripts/sync_shared.py")
    for s in sync_shared.SKILLS:
        if s not in SKILLS:
            err("scripts/sync_shared.py", f"unknown skill {s}")
    m = re.search(r"\*\*Review by:\*\* (\d{4}-\d{2}-\d{2})", read(sync_shared.GUIDE))
    if not m:
        err(sync_shared.GUIDE, "no 'Review by' date")
    elif datetime.date.fromisoformat(m.group(1)) < datetime.date.today():
        warnings.append(f"shared/best-models.md: the model review was due on {m.group(1)}")


def check_triggers() -> None:
    path = ROOT / "evals/triggers.json"
    rows = json.loads(read(path))
    seen = set()
    for r in rows:
        if r["prompt"] in seen:
            err(path, f"repeated prompt: {r['prompt']}")
        seen.add(r["prompt"])
        if r["skill"] not in SKILLS:
            err(path, f"unknown skill {r['skill']}")


def check_scripts() -> None:
    for s in [*ROOT.glob("scripts/*.py"), *ROOT.glob("adflex-*/scripts/*.py")]:
        try:
            compile(read(s), str(s), "exec")
        except SyntaxError as e:
            err(s, f"doesn't compile: {e}")
    r = subprocess.run(["bash", "-n", str(ROOT / "setup")], capture_output=True, text=True)
    if r.returncode:
        err("setup", r.stderr.strip())


def main() -> int:
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        return 0
    for check in (
        check_frontmatter, check_shape, check_manifests, check_lists, check_references,
        check_names, check_guide, check_triggers, check_scripts,
    ):
        before = len(errors)
        check()
        mark = "ok  " if len(errors) == before else "FAIL"
        print(f"{mark} {check.__name__.removeprefix('check_')}")
    for w in warnings:
        print(f"::warning::{w}")
    for e in errors:
        print(f"::error::{e}")
    print(f"\n{len(SKILLS)} skills, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
