#!/usr/bin/env python3
"""Fill README.md's generated sections from profile/. With --check, only report whether they are current."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
GITHUB = "https://github.com/Kataglyphis"

# Headings of profile/skills/en.json; every heading not named here is a skill.
INTERESTS = ("Hobbies", "Languages")
NOT_SHOWN = ("Driving license", "Other licenses")


def load(name):
    return json.loads((ROOT / "profile" / name).read_text(encoding="utf-8"))


def header(profile):
    name = f"{profile['firstName']} {profile['lastName']}"
    return f"# ✨ {name}\n\n**{profile['role']}** · 📍 {profile['location']}\n\n> {profile['quotation']}"


def skills(groups):
    """One row per area; "Databases (basic knowledge)" is the area Databases at that level."""
    areas = {}
    for heading, items in groups.items():
        if heading in INTERESTS + NOT_SHOWN:
            continue
        area, _, level = heading.partition(" (")
        level = level.removesuffix(")")
        prefix = f"*{level[0].upper()}{level[1:]}:* " if level else ""
        areas.setdefault(area, []).append(prefix + " · ".join(items))
    rows = [f"| **{area}** | {'<br>'.join(cells)} |" for area, cells in areas.items()]
    return "\n".join(["| Area | Skills |", "| --- | --- |", *rows])


def projects(featured):
    lines = []
    for project in featured:
        demo = f" [Live demo]({project['demo']})" if "demo" in project else ""
        repo = project["repo"]
        lines.append(f"- {project['emoji']} [**{repo}**]({GITHUB}/{repo}) — {project['summary']}{demo}")
    return "\n".join(lines)


def interests(groups):
    return "\n".join(f"- **{heading}:** {' · '.join(groups[heading])}" for heading in INTERESTS)


def contact(profile):
    links = {"Website": profile["website"], **profile["links"]}
    return " · ".join(f"[{name}]({url})" for name, url in links.items())


def replace_section(text, name, body):
    start, end = f"<!-- profile:{name} -->", f"<!-- /profile:{name} -->"
    if text.count(start) != 1 or text.count(end) != 1:
        sys.exit(f"README.md needs exactly one {start} and one {end}")
    before, rest = text.split(start)
    after = rest.split(end)[1]
    return f"{before}{start}\n{body}\n{end}{after}"


def main():
    profile, groups = load("profile.json"), load("skills/en.json")
    sections = {
        "header": header(profile),
        "skills": skills(groups),
        "projects": projects(load("projects.json")["featured"]),
        "interests": interests(groups),
        "contact": contact(profile),
    }
    current = README.read_text(encoding="utf-8")
    text = current
    for name, body in sections.items():
        text = replace_section(text, name, body)
    if text == current:
        print("README.md matches profile/.")
    elif "--check" in sys.argv[1:]:
        sys.exit("README.md does not match profile/. Run: python3 scripts/render_readme.py")
    else:
        README.write_text(text, encoding="utf-8", newline="\n")
        print("README.md updated from profile/.")


if __name__ == "__main__":
    main()
