<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arcorbis/.github/main/brand/org/org-lockup-dark.svg">
  <img alt="arcorbis" src="https://raw.githubusercontent.com/arcorbis/.github/main/brand/org/org-lockup.svg" height="64">
</picture>

arcorbis is a personal project, and this organization holds all of it: the budget application, the infrastructure that builds and runs it, and the tooling shared by every repository. Each repository's own README holds its details.

## Repositories

| Role | Repository | Purpose |
|---|---|---|
| Application | `budget` (private) | Personal budget application, in Django |
| Infrastructure | `homelab-infra` (private) | Homelab configuration and Ansible playbooks |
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
    renovate["renovate-config"]
    actions["actions"]
    plugins["claude-plugins"]
  end

  subgraph app["Application"]
    budget["budget"]
  end

  subgraph infra["Infrastructure"]
    scaler["action-runner-scaler"]
    cloudflareInfra["cloudflare-infra"]
    homelab["homelab-infra"]
    gcpInfra["gcp-infra"]
  end

  subgraph platforms["Platforms"]
    github[("GitHub Actions")]
    google[("Google Cloud")]
    bitwarden[("Bitwarden<br/>Secrets Manager")]
    cloudflare[("Cloudflare")]
    host[("Homelab host<br/>runners and services")]
  end

  shared -- "used by every repository" --> app
  shared -- "used by every repository" --> infra
  budget -- "CI jobs" --> github
  scaler -- "takes waiting jobs" --> github
  scaler -- "reads its App key" --> bitwarden
  scaler -- "starts runners" --> host
  gcpInfra -- "projects and identities" --> google
  cloudflareInfra -- "reads provider credentials" --> bitwarden
  cloudflareInfra -- "DNS and access" --> cloudflare
  cloudflare -- "secure access" --> host
  homelab -- "configures" --> host

  classDef sharedNode fill:#ECE8FD,stroke:#4B2BD6,color:#14233D
  classDef appNode fill:#F8EDD3,stroke:#B98A3C,color:#14233D
  classDef infraNode fill:#FFE9DB,stroke:#FF6B1A,color:#14233D
  classDef platformNode fill:#E3E8F1,stroke:#14233D,color:#14233D
  class renovate,actions,plugins sharedNode
  class budget appNode
  class scaler,gcpInfra,cloudflareInfra,homelab infraNode
  class github,google,bitwarden,cloudflare,host platformNode
  style shared fill:#4B2BD61A,stroke:#4B2BD6
  style app fill:#B98A3C1A,stroke:#B98A3C
  style infra fill:#FF6B1A1A,stroke:#FF6B1A
  style platforms fill:#14233D1A,stroke:#14233D
```

- Every repository extends the Renovate preset, enables the plugin marketplace and calls the shared actions, each pinned by release tag.
- Public repositories run CI on GitHub-hosted runners only. Private repositories can also use the self-hosted runners.
- Infrastructure is code: Terraform for the cloud platforms, configuration and Ansible for the homelab.
- No secret lives in a repository. Bitwarden Secrets Manager holds them. The runner scaler reads its GitHub App key from it, and the Terraform workflows read their provider credentials from it. Google Cloud identity federation grants the apply workflow its Bitwarden token without a stored key.

## How work flows

```mermaid
flowchart LR
  epic["Epic"] --> milestone["Milestone"] --> step["Step"] --> pr["Pull request"] --> develop["develop"] --> main["main"] --> release["Release"]

  classDef issue fill:#F8EDD3,stroke:#B98A3C,color:#14233D
  classDef code fill:#ECE8FD,stroke:#4B2BD6,color:#14233D
  class epic,milestone,step issue
  class pr,develop,main,release code
```

```mermaid
sequenceDiagram
  box rgba(185,138,60,0.15) People and agents
    participant owner as Owner
    participant agents as Coding agents
  end
  box rgba(75,43,214,0.12) GitHub
    participant github as Issues and board
    participant repository as Repository
    participant automation as Release automation
  end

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

- An epic is a goal. It holds milestones, and each milestone holds one issue per step. All are GitHub issues, tracked on an organization project board.
- The owner approves each step's design before work starts. Coding agents then implement it under their own account and open the pull request.
- The owner approves and merges every pull request into `develop`. `develop` merges into `main` by a merge commit. In a released repository, each merge into `main` produces a release and its changelog.
- Commits follow Conventional Commits. The `arcorbis-workflow` plugin states the shared procedures. Each repository states its rules in `CLAUDE.md`.
