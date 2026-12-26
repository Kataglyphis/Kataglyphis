# Kataglyphis profile repository

Follow the [rules for every family repository](https://github.com/Kataglyphis/ANTfrastructure/blob/develop/AGENTS.md#rules-for-every-family-repository).

Before adding a Bash or PowerShell helper, workflow, or quality check, search this
repository and `third_party/ANTfrastructure` for reusable functionality. Use or
extend the hub implementation and pass profile-specific values as arguments.
See [the hub adoption guide](third_party/ANTfrastructure/docs/adopting-in-a-new-project.md#reuse-before-adding-functionality).

The scripts under `scripts/lib/` are bootstrap copies needed before the submodule
is available. Keep them synchronized with the hub's declared templates; make
behavior changes in ANTfrastructure first. Use `scripts/renovate-local.sh` for
dependency and direct-submodule updates ([how](docs/dependency-updates.md)).

Prefer local runs: [how](https://github.com/Kataglyphis/ANTfrastructure/blob/develop/docs/consumer-image-contract.md#run-it-locally-first).

`profile/` is the one source of the owner's personal details: `profile.json`, the photo and the
skills per language ([profile/README.md](profile/README.md)). Other repositories read them from
here; do not copy them elsewhere. The README's `<!-- profile:… -->` sections are generated from it:
never edit them by hand, change `profile/` and run `python3 scripts/render_readme.py`.
