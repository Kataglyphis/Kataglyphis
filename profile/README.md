# Profile

The one source of the owner's personal details. Repositories read them from here instead of keeping
a copy. Licence files still name the owner as copyright holder.

| File | Holds |
|---|---|
| `profile.json` | Name, role, location, business email, website, quotation, links |
| `photo.jpg` | The portrait |
| `skills/de.json`, `skills/en.json`, `skills/fr.json` | Skills per language: a heading, then a list of items |
| `projects.json` | The featured projects, in order: the repository, an emoji and a one-line summary for the README, an image path in that repository, and a live demo if there is one; and `skills`, the projects behind a skill |

Paths in `profile.json` are relative to this repository's root. A consumer that mounts it as a
submodule at `third_party/Kataglyphis` prefixes them with that folder.

`links` maps a display name to a full `https://` URL, in the order to show them.

## The README

The front page's header, skills, featured projects, interests and contact links are generated from these files
(skills and interests from `skills/en.json`). After a change here, run `python3 scripts/render_readme.py` and commit
both. CI fails a pull request whose README does not match, and updates the README itself after a direct push to
`develop`. A featured project
with a `demo` is shown with its picture. Text outside the `<!-- profile:… -->` markers is written by hand. The licence groups are left out.

## Linking a skill to projects

The website shows the projects behind a skill when a visitor points at it. It finds most of them by itself. A
repository belongs to a skill when one of its GitHub topics names it, or when a noticeable part of its code is in that
language. So a new Rust project appears under Rust, and the topic `docker` adds a project to Docker.

`skills` in `projects.json` is for what GitHub cannot tell, such as NumPy or Raspberry Pi. Its keys are the names from
`skills/en.json` without the part in brackets. A skill listed there shows exactly its list, in that order.

## Using it

- **A Flutter app** adds the submodule, lists `third_party/Kataglyphis/profile/` and
  `third_party/Kataglyphis/profile/skills/` under `assets`, and loads `profile.json` at startup.
  The website (`jotrockenmitlocken`) and OmniAccelerANT do this.
- **A README** links to [the profile](../README.md#-connect-with-me) instead of copying contact
  details.

Change a detail here, then bump the submodule in each consumer.
