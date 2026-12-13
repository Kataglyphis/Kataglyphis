# AGENTS.md — Kataglyphis profile

The GitHub profile page: `README.md` is what github.com/Kataglyphis shows. The
[family rules](https://github.com/Kataglyphis/ANTfrastructure/blob/develop/AGENTS.md#rules-for-every-family-repository) apply: reuse
the hub first, comment only the why, search with `rg`, open pull requests against `develop`.

- Keep the README a profile for visitors: who the owner is, featured projects, contact. Procedures
  belong here or in the hub.
- `scripts/lib/` holds bootstrap copies of hub templates, needed before the submodule exists. Re-copy
  them from the hub and make behaviour changes in ANTfrastructure first.
- `bash scripts/renovate-local.sh` reports what is behind. `--apply`, only when the owner asks, moves
  the workflow and submodule pins through the hub's Renovate driver and initializes a missing hub
  first. A report or `--apply --dry-run` needs the hub initialized. From WSL on a Windows checkout,
  the hub's helper uses Windows Git.
- Run checks locally in the family image first
  ([how](https://github.com/Kataglyphis/ANTfrastructure/blob/develop/docs/consumer-image-contract.md#run-it-locally-first)).
