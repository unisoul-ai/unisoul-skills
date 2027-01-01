#!/usr/bin/env python3
"""Generate or check plugins/unisoul-lite, the hooks-free copy of plugins/unisoul.

Run through scripts/check-plugin-skills.sh, which refreshes the skills first.
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "plugins" / "unisoul"
TARGET = ROOT / "plugins" / "unisoul-lite"
MANIFESTS = (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json")


def fail(message):
    raise SystemExit("unisoul-lite: " + message)


def files(folder):
    result = {}
    if folder.is_symlink():
        fail(str(folder.relative_to(ROOT)) + " must not be a symlink")
    if not folder.exists():
        if folder == SOURCE:
            fail("missing " + str(folder.relative_to(ROOT)))
        return result
    for path in sorted(folder.rglob("*")):
        if path.is_symlink():
            fail("symlink not supported: " + str(path.relative_to(ROOT)))
        if path.is_file():
            result[path.relative_to(folder).as_posix()] = path
    return result


def manifest(data, name):
    text = data.decode("utf-8")
    source = json.loads(text)
    value = dict(source)
    hooks = value.pop("hooks", None)
    if isinstance(hooks, str):
        rel = hooks[2:] if hooks.startswith("./") else hooks
        if not rel.startswith("hooks/") or ".." in Path(rel).parts:
            fail("keep hook configuration inside plugins/unisoul/hooks/: " + name)
    elif hooks is not None and not isinstance(hooks, dict):
        fail("unsupported hooks declaration in " + name)
    value["name"] = "unisoul-lite"
    if "displayName" in value:
        value["displayName"] = "Unisoul Lite"

    # Preserve the source formatting (for example, single-line keyword lists).
    output = []
    for line in text.splitlines(keepends=True):
        if re.match(r'^  "hooks":', line):
            if not isinstance(hooks, str) or line.rstrip().rstrip(",").count(":") != 1:
                return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
            continue
        for key in ("name", "displayName"):
            if key in value and re.match(r'^  "' + key + r'":', line):
                comma = "," if line.rstrip().endswith(",") else ""
                line = "  " + json.dumps(key) + ": " + json.dumps(value[key], ensure_ascii=False) + comma + "\n"
                break
        output.append(line)
    result = "".join(output)
    try:
        same = json.loads(result) == value
    except json.JSONDecodeError:
        same = False
    if not same:
        result = json.dumps(value, indent=2, ensure_ascii=False) + "\n"
    return result.encode("utf-8")


def readme(text):
    def code(value):
        return value.replace("~", chr(96))

    def replace(old, new):
        nonlocal text
        old, new = code(old), code(new)
        if old not in text:
            fail("README text changed; update scripts/sync-plugin-lite.py: " + repr(old))
        text = text.replace(old, new)

    def replace_section(heading, new):
        nonlocal text
        pattern = re.compile(r"^" + re.escape(heading) + r"\n.*?(?=^## |\Z)", re.M | re.S)
        if not pattern.search(text):
            fail("README section missing: " + heading)
        text = pattern.sub(lambda _: code(new), text, count=1)

    replace("# Unisoul plugin for Claude Code and Cursor", "# Unisoul Lite plugin for Claude Code and Cursor")
    intro = "Connects an Agent to [Unisoul](https://www.unisoul.ai) and teaches it to work from shared Knowledge and Projects."
    replace(intro, intro + " Unisoul Lite includes the same MCP server, skills, commands and icons as the Unisoul plugin, without hooks.")
    replace("| Hooks | Two short reminders, **off by default** |", "| Hooks | None |")
    replace("For the same plugin without hooks, install [Unisoul Lite](../unisoul-lite/README.md) with ~/plugin install unisoul-lite@unisoul~. Install only one of the two, because both connect the same MCP server.",
            "Install only one of Unisoul and Unisoul Lite, because both connect the same MCP server.")
    replace("/plugin install unisoul@unisoul", "/plugin install unisoul-lite@unisoul")
    replace("~claude --plugin-dir ./plugins/unisoul~", "~claude --plugin-dir ./plugins/unisoul-lite~")
    replace("cp -R unisoul-skills/plugins/unisoul", "cp -R unisoul-skills/plugins/unisoul-lite")
    replace(".cursor/plugins/local/unisoul\n", ".cursor/plugins/local/unisoul-lite\n")
    replace("~/unisoul:project DEV~", "~/unisoul-lite:project DEV~")
    text = re.sub(r"^\*\*Team marketplace\.\*\*.*?\n\n", "", text, flags=re.M | re.S)
    replace_section("## Hooks", "")
    replace_section("## Maintain the plugin", """## Maintain the plugin

This folder is generated from ~plugins/unisoul/~, without its hooks. Don't edit it directly.
Edit skills in [~skills/~](../../skills) at the root of the repository, and edit the rest of
the plugin in ~plugins/unisoul/~. Then run:

~~~sh
scripts/check-plugin-skills.sh --write   # refresh the copies
scripts/check-plugin-skills.sh           # fail if a copy differs
~~~

""")
    return text


def expected_files():
    source = files(SOURCE)
    for name in MANIFESTS:
        if name not in source:
            fail("missing manifest: " + name)
    content = {}
    for name, path in source.items():
        if name.startswith("hooks/"):
            continue
        data = path.read_bytes()
        if name in MANIFESTS:
            data = manifest(data, name)
        elif name == "README.md":
            data = readme(data.decode("utf-8")).encode("utf-8")
        content[name] = (data, bool(path.stat().st_mode & 0o111))

    for name, (data, _) in content.items():
        base = Path(name).name
        if base in ("hooks.json", "cursor-hooks.json"):
            fail("hook file remains: " + name)
        if base in ("plugin.json", "settings.json"):
            value = json.loads(data)
            if isinstance(value, dict) and "hooks" in value:
                fail("hooks declared in " + name)
        if name.endswith(".md") and name.split("/")[0] in ("skills", "commands", "agents"):
            front = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", data.decode("utf-8"), re.S)
            if front and re.search(r"""^["']?hooks["']?\s*:""", front.group(1), re.M):
                fail("hooks declared in frontmatter: " + name)
    return content


def main():
    mode = sys.argv[1:]
    if mode not in ([], ["--write"]):
        fail("usage: scripts/sync-plugin-lite.py [--write]")
    content = expected_files()
    actual = files(TARGET)
    if mode == ["--write"]:
        if TARGET.exists():
            shutil.rmtree(TARGET)
        for name, (data, executable) in content.items():
            path = TARGET / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            path.chmod(0o755 if executable else 0o644)
        return
    differences = set(content) ^ set(actual)
    for name in set(content) & set(actual):
        data, executable = content[name]
        path = actual[name]
        if path.read_bytes() != data or bool(path.stat().st_mode & 0o111) != executable:
            differences.add(name)
    if differences:
        for name in sorted(differences):
            print("Unisoul Lite differs: plugins/unisoul-lite/" + name, file=sys.stderr)
        fail("edit plugins/unisoul/, then run: scripts/check-plugin-skills.sh --write")
    print("Unisoul Lite matches the plugin without hooks.")


if __name__ == "__main__":
    main()
