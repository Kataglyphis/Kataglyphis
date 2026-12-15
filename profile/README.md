# Profile

The one source of the owner's personal details. Repositories read them from here instead of keeping
a copy. Licence files still name the owner as copyright holder.

| File | Holds |
|---|---|
| `profile.json` | Name, role, location, business email, website, quotation, links |
| `photo.jpg` | The portrait |
| `skills/de.json`, `skills/en.json`, `skills/fr.json` | Skills per language: a heading, then a list of items |
| `projects.json` | The featured projects, in order: the repository, an image path in that repository, and a live demo if there is one |

Paths in `profile.json` are relative to this repository's root. A consumer that mounts it as a
submodule at `third_party/Kataglyphis` prefixes them with that folder.

`links` maps a display name to a full `https://` URL, in the order to show them.

The README's "Featured Projects" list shows the same repositories as `projects.json`: change both together.

## Using it

- **A Flutter app** adds the submodule, lists `third_party/Kataglyphis/profile/` and
  `third_party/Kataglyphis/profile/skills/` under `assets`, and loads `profile.json` at startup.
  The website (`jotrockenmitlocken`) does this.
- **A README** links to [the profile](../README.md#-connect-with-me) instead of copying contact
  details.

Change a detail here, then bump the submodule in each consumer.
