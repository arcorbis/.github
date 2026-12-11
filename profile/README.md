<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arcorbis/.github/main/brand/org/org-lockup-dark.svg">
  <img alt="arcorbis" src="https://raw.githubusercontent.com/arcorbis/.github/main/brand/org/org-lockup.svg" height="64">
</picture>

A personal budget application, and the infrastructure and shared tooling that build, test and run it. Application repositories hold application code. Hosts, deployment and operations live in the infrastructure repositories.

## Repositories

| Role | Repository | Purpose |
|---|---|---|
| Application | `budget` (private) | The personal budget application |
| Infrastructure | `homelab-infra` (private) | Configuration of the self-hosted services |
| Infrastructure | [`action-runner-scaler`](https://github.com/arcorbis/action-runner-scaler) | Starts one short-lived CI runner per waiting job |
| Infrastructure | `cloudflare-infra` (private) | DNS and access rules, as code |
| Infrastructure | `gcp-infra` (private) | Cloud projects and identities, as code |
| Shared tooling | [`actions`](https://github.com/arcorbis/actions) | Shared CI actions for releases and issue tracking |
| Shared tooling | [`claude-plugins`](https://github.com/arcorbis/claude-plugins) | Shared skills for coding agents |
| Shared tooling | [`renovate-config`](https://github.com/arcorbis/renovate-config) | Shared dependency update rules |
| Organization | [`.github`](https://github.com/arcorbis/.github) | This profile and the brand files |

## How the repositories fit together

```mermaid
flowchart TB
  shared["Shared tooling<br/>actions, claude-plugins, renovate-config"]
  app["Application<br/>budget"]
  infra["Infrastructure<br/>homelab-infra, action-runner-scaler,<br/>cloudflare-infra, gcp-infra"]

  shared -- "CI, agent skills, dependency rules" --> app
  shared -- "CI, agent skills, dependency rules" --> infra
  infra -- "CI runners, services, network" --> app
```

- Every repository uses the shared tooling, pinned by release tag.
- Public repositories run CI on GitHub-hosted runners. Private repositories can also use the self-hosted runners.
- No secret lives in a repository.

## How work flows

```mermaid
flowchart LR
  epic["Epic"] --> milestone["Milestone"] --> step["Step"] --> pr["Pull request"] --> develop["develop"] --> main["main"] --> release["Release"]
```

- An epic is a goal. It holds milestones, and each milestone holds steps. Each is a GitHub issue, tracked on an organization project board.
- A step lands on `develop`, usually through one pull request. `develop` merges into `main`. In a released repository, each merge into `main` produces a release and its changelog.
- Coding agents do most of the work under their own account. The owner approves each design before work starts, and approves every merge.
- Commits follow Conventional Commits. Each repository states its rules in `CLAUDE.md`.
