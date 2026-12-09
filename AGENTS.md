# Kataglyphis profile repository

Before adding a Bash or PowerShell helper, workflow, or quality check, search this
repository and `third_party/ANTfrastructure` for reusable functionality. Use or
extend the hub implementation and pass profile-specific values as arguments.
See [the hub adoption guide](third_party/ANTfrastructure/docs/adopting-in-a-new-project.md#reuse-before-adding-functionality).

The scripts under `scripts/lib/` are bootstrap copies needed before the submodule
is available. Keep them synchronized with the hub's declared templates; make
behavior changes in ANTfrastructure first. Use `scripts/renovate-local.sh` for
dependency and direct-submodule updates.

Prefer local runs: [how](https://github.com/Kataglyphis/ANTfrastructure/blob/develop/docs/consumer-image-contract.md#run-it-locally-first).

## Local first

Run as much as possible locally before you push: gates, tests and image-bound steps, in the family image (ghcr.io/kataglyphis/kataglyphis_beschleuniger, pulled with nerdctl pull --platform linux/amd64). GitHub runners are the bottleneck: they queue for hours. Push only what is green locally. Keep GitHub runs for what the host lacks (GPU, secrets, Pages) and for the develop-red issues that only a GitHub run closes. Merges still need green GitHub checks and the owner's approval. Superseded queued runs may be cancelled; current heads and open pull requests stay.

The full context for this rule is in the AGENTS.md of the ANTfrastructure hub.
