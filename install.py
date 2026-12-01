#!/usr/bin/env python3
"""Create a subject vault for one agent beneath the caller's current directory."""

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path
import shlex
import sys
from typing import Callable, Optional

ROOT = Path(__file__).resolve().parent
VAULT_DIRECTORIES = ("Sources", "topics", "lessons", "assets", "learning-records")
# Placeholders are filled in Markdown only, never in the vendored Obsidian plugins.
TEMPLATED_SUFFIXES = {".md"}


def pi_settings():
    """Keep three global Pi extensions and the local skill; exclude the rest, including later additions."""
    # Resolve global resources in project scope so these filters take precedence.
    extensions = str(Path.home() / ".pi/agent/extensions")
    skills = str(Path.home() / ".pi/agent/skills")
    return {"skills": [skills, "!" + skills + "/**"], "extensions": [
        extensions,
        "!" + extensions + "/**",
        "+" + extensions + "/ask-user-question.ts",
        "+" + extensions + "/web-search/index.ts",
        "+" + extensions + "/web-fetch/index.ts",
    ]}


def claude_settings():
    """Turn off the user's plugins and personal skills found now; Claude Code has no pattern filter."""
    config = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    user_settings = config / "settings.json"
    enabled = {}
    if user_settings.is_file():
        enabled = json.loads(user_settings.read_text("utf-8")).get("enabledPlugins") or {}
    settings = {}
    plugins = {name: False for name, on in sorted(enabled.items()) if on}
    if plugins:
        settings["enabledPlugins"] = plugins
    skills = {path.parent.name: "off" for path in sorted((config / "skills").glob("*/SKILL.md"))}
    if skills:
        settings["skillOverrides"] = skills
    return settings


@dataclass(frozen=True)
class Agent:
    """What differs between agents; everything else comes from the shared vault and teach/."""
    skill_dir: Path
    settings_file: Optional[Path]
    settings: Optional[Callable[[], dict]]
    start: str
    invoke: str


AGENTS = {
    "pi": Agent(Path(".pi/skills/teach"), Path(".pi/settings.json"), pi_settings, "pi", "/skill:teach"),
    "claude": Agent(Path(".claude/skills/teach"), Path(".claude/settings.json"), claude_settings, "claude", "/teach"),
    "antigravity": Agent(Path(".agents/skills/teach"), None, None, "agy", "/teach"),
}


def tree(source, destination, replacements):
    if not source.is_dir():
        raise FileNotFoundError(f"Missing installer resources: {source}")
    files = {}
    for path in sorted(source.rglob("*")):
        if path.is_file():
            content = path.read_bytes()
            if path.suffix in TEMPLATED_SUFFIXES:
                for placeholder, value in replacements.items():
                    content = content.replace(placeholder.encode("utf-8"), value.encode("utf-8"))
            files[destination / path.relative_to(source)] = content
    return files


def vault_files(name, subject):
    """Read the local distribution before making any destination changes."""
    agent = AGENTS[name]
    replacements = {"{{subject}}": subject, "{{skill_dir}}": agent.skill_dir.as_posix()}
    files = {}
    for source, destination in (
        (ROOT / "vault", Path(".")),
        (ROOT / "teach", agent.skill_dir),
        (ROOT / name / "vault", Path(".")),
    ):
        for relative, content in tree(source, destination, replacements).items():
            if relative in files:
                raise ValueError(f"Two installer resources claim {relative}")
            files[relative] = content
    if agent.settings_file is not None:
        files[agent.settings_file] = (json.dumps(agent.settings(), indent=2) + "\n").encode("utf-8")
    return files


def destination_directories(files):
    directories = {Path(name) for name in VAULT_DIRECTORIES}
    for relative in files:
        directories.update(relative.parents)
    return sorted(directories, key=lambda path: (len(path.parts), str(path)))


def check_destination(vault, files, directories):
    """Reject redirects and path-type conflicts before creating anything."""
    for relative in [*directories, *files]:
        target = vault / relative
        if target.is_symlink():
            raise ValueError(f"Refusing symlink destination: {target}")
        if target.exists():
            if relative in files and not target.is_file():
                raise ValueError(f"Expected a file destination: {target}")
            if relative not in files and not target.is_dir():
                raise ValueError(f"Expected a directory destination: {target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agent", choices=sorted(AGENTS), help="The agent that will teach in this vault")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing files")
    args = parser.parse_args()
    subject = input("Subject name: ").strip()
    if (not subject or subject.startswith(".") or "/" in subject or "\\" in subject
            or any(ord(char) < 32 or ord(char) == 127 for char in subject)):
        raise ValueError("Use one visible subject folder name, not a path (for example: Linear Algebra).")
    vault = Path.cwd() / subject
    files = vault_files(args.agent, subject)
    directories = destination_directories(files)
    check_destination(vault, files, directories)
    if args.dry_run:
        print(f"Would set up vault: {vault}")
        for directory in directories:
            print(f"Ensure directory {directory}/")
        for relative in files:
            action = "Keep existing" if (vault / relative).exists() else "Create"
            print(f"{action} {relative}")
        return
    for directory in directories:
        (vault / directory).mkdir(exist_ok=True)
    for relative, content in files.items():
        target = vault / relative
        try:
            with target.open("xb") as output:
                output.write(content)
            print(f"Created {relative}")
        except FileExistsError:
            print(f"Kept existing {relative}")
    agent = AGENTS[args.agent]
    print(f"\nVault: {vault}")
    print("Open this folder as a vault in Obsidian; click lessons for its index, or open lessons/lessons.md.")
    print("If plugin settings already existed, enable Folder Notes and Style HTML Viewer manually.")
    print("Keep other HTML viewers disabled; existing plugin settings are preserved.")
    print(f"Start {args.agent}: cd {shlex.quote(str(vault))} && {agent.start}")
    print(f"Trust the folder when prompted, then run {agent.invoke}.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nInstallation cancelled.", file=sys.stderr)
        sys.exit(1)
    except (OSError, ValueError) as error:
        print(f"Installation failed: {error}", file=sys.stderr)
        sys.exit(1)
