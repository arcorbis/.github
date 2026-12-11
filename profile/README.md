<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arcorbis/.github/main/brand/org/org-lockup-dark.svg">
  <img alt="arcorbis" src="https://raw.githubusercontent.com/arcorbis/.github/main/brand/org/org-lockup.svg" height="64">
</picture>

A personal budget application, and the infrastructure and shared tooling that build, test and run it. Application repositories hold application code only. Hosts, deployment and operations live in the infrastructure repositories.

## Repositories

| Role | Repository | Purpose |
|---|---|---|
| Application | `budget` (private) | Personal budget engine and web application, in Django |
| Infrastructure | `homelab-infra` (private) | Configuration of the homelab services, one directory per service, and the CI runner image |
| Infrastructure | [`action-runner-scaler`](https://github.com/arcorbis/action-runner-scaler) | Go service that starts one ephemeral self-hosted runner per waiting job |
| Infrastructure | `cloudflare-infra` (private) | Terraform for Cloudflare DNS, Access and Tunnels |
| Infrastructure | `gcp-infra` (private) | Terraform for the Google Cloud projects and identities |
| Shared tooling | [`actions`](https://github.com/arcorbis/actions) | Shared GitHub Actions for releases, merges and project intake |
| Shared tooling | [`claude-plugins`](https://github.com/arcorbis/claude-plugins) | Claude Code plugin marketplace: the shared agent skills |
| Shared tooling | [`renovate-config`](https://github.com/arcorbis/renovate-config) | Shared Renovate preset |
| Organization | [`.github`](https://github.com/arcorbis/.github) | This profile and the brand files |

## Architecture

```mermaid
flowchart TB
  subgraph shared["Shared tooling"]
    actions["actions"]
    plugins["claude-plugins"]
    renovate["renovate-config"]
  end

  subgraph app["Application"]
    budget["budget<br/>Django"]
  end

  subgraph infra["Infrastructure"]
    scaler["action-runner-scaler<br/>Go"]
    homelab["homelab-infra"]
    cloudflareInfra["cloudflare-infra<br/>Terraform"]
    gcpInfra["gcp-infra<br/>Terraform"]
  end

  subgraph platforms["Platforms"]
    github[("GitHub Actions")]
    host[("Homelab host<br/>runners and services")]
    cloudflare[("Cloudflare")]
    google[("Google Cloud")]
  end

  shared -- "used by every repository" --> app
  shared -- "used by every repository" --> infra
  budget -- "CI jobs" --> github
  scaler -- "takes waiting jobs" --> github
  scaler -- "starts runners" --> host
  homelab -- "configures" --> host
  cloudflareInfra -- "DNS and access" --> cloudflare
  cloudflare -- "secure access" --> host
  gcpInfra -- "projects and identities" --> google
```

- Every repository extends the Renovate preset, enables the plugin marketplace and calls the shared actions, each pinned by release tag.
- Public repositories run CI on GitHub-hosted runners only. Private repositories can also use the self-hosted runners, in small, medium and large classes.
- Infrastructure is code: Terraform for the cloud platforms, one directory per service for the homelab.
- No secret lives in a repository. Workflows read secrets from a secrets manager or obtain them through identity federation.

## How work flows

```mermaid
flowchart LR
  epic["Epic"] --> milestone["Milestone"] --> step["Step"] --> pr["Pull request"] --> develop["develop"] --> main["main"] --> release["Release"]
```

```mermaid
sequenceDiagram
  participant owner as Owner
  participant agents as Coding agents
  participant github as Issues and board
  participant repository as Repository
  participant automation as Release automation

  owner->>github: epic and milestones
  agents->>github: step design
  owner->>agents: approves the design
  Note over agents: follow the claude-plugins skills
  agents->>repository: pull request, from their own account
  Note over repository: Renovate opens dependency updates
  owner->>repository: approves and merges into develop
  repository->>automation: develop merged into main
  automation->>repository: release, changelog and tag
```

- An epic is a goal with a value score. It holds milestones, and each milestone holds one issue per step. All are GitHub issues, tracked on an organization project board by status and size.
- The owner approves each step's design before work starts. Coding agents then implement it under their own account, following the shared skills, and open the pull request.
- The owner approves and merges every pull request into `develop`. `develop` merges into `main` by a merge commit. In a released repository, each merge into `main` produces a release and its changelog.
- Tests are layered: each step tests its own code, each milestone closes with a test step, each epic closes with an end-to-end milestone.
- Commits follow Conventional Commits. Each repository states its rules in `CLAUDE.md` and its workflow settings in `docs/workflow.md`.
