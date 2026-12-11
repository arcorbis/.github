<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arcorbis/.github/main/brand/org/org-lockup-dark.svg">
  <img alt="arcorbis" src="https://raw.githubusercontent.com/arcorbis/.github/main/brand/org/org-lockup.svg" height="64">
</picture>

A personal budget application and the infrastructure, tooling and agent workflow that build, test and run it. Application repositories hold application code only. Hosts, deployment and operations live in the infrastructure repositories.

## Repositories

| Repository | Holds | Visibility | Changes land by |
|---|---|---|---|
| `budget` | Personal budget engine and web application, Django and SQLite | private | pull request into `develop` |
| `homelab-infra` | Configuration of the homelab services, one directory per service, and the `action-runner` image | private | direct push to `develop`, then `main` |
| [`action-runner-scaler`](https://github.com/arcorbis/action-runner-scaler) | Go service that starts one ephemeral self-hosted runner per waiting job, on Podman or macOS | public | pull request into `develop` |
| [`actions`](https://github.com/arcorbis/actions) | Shared composite actions: release, merge, merge-back, project intake, closing issues | public | pull request into `develop` |
| [`claude-plugins`](https://github.com/arcorbis/claude-plugins) | Claude Code plugin marketplace: workflow, API and observability skills | public | pull request into `develop` |
| [`renovate-config`](https://github.com/arcorbis/renovate-config) | Shared Renovate preset | public | pull request |
| `cloudflare-infra` | Terraform for Cloudflare DNS, Access and Tunnels | private | pull request into `main`, applied from CI |
| `gcp-infra` | Terraform for the Google Cloud projects and identities | private | pull request into `main`, applied by the owner |
| [`.github`](https://github.com/arcorbis/.github) | This profile and the brand files | public | pull request into `main` |

## Architecture

```mermaid
flowchart LR
  subgraph shared["Shared tooling (public)"]
    renovate["renovate-config<br/>Renovate preset"]
    plugins["claude-plugins<br/>agent skills"]
    actions["actions<br/>release and project actions"]
  end

  subgraph product["Application (private)"]
    budget["budget<br/>Django engine and pages"]
  end

  subgraph infra["Infrastructure"]
    homelab["homelab-infra<br/>services and runner image"]
    scaler["action-runner-scaler<br/>ephemeral runners"]
    cloudflare["cloudflare-infra<br/>DNS, Access, Tunnels"]
    gcp["gcp-infra<br/>projects and identities"]
  end

  subgraph external["Outside services"]
    github[("GitHub<br/>Actions, Projects, GHCR")]
    bitwarden[("Bitwarden<br/>Secrets Manager")]
    cloudflareService[("Cloudflare")]
    googleCloud[("Google Cloud")]
  end

  every["every repository"]

  renovate -. "dependency updates" .-> every
  plugins -. "agent skills, pinned by vX.Y.Z" .-> every
  actions -. "release and project actions, pinned by vX.Y.Z" .-> every

  homelab -- "publishes action-runner image" --> github
  homelab -- "runs and configures" --> scaler
  scaler -- "one runner per queued job:<br/>small, medium, large" --> github
  scaler -- "reads its App key" --> bitwarden
  github -- "self-hosted jobs" --> budget & homelab & cloudflare & gcp

  gcp -- "projects and keyless identities" --> googleCloud
  cloudflare -- "federated identity of the apply" --> googleCloud
  cloudflare -- "plan and apply" --> cloudflareService
  cloudflare -- "provider credentials" --> bitwarden
```

- Public repositories run their workflows on GitHub-hosted runners only. Private repositories also use the self-hosted pool that `action-runner-scaler` starts, in three size classes.
- Every repository extends the Renovate preset and enables the plugin marketplace. Every action is pinned by tag. The shared actions and the marketplace are pinned by their release tag, `vX.Y.Z`, and Renovate moves the pins.
- GitHub Apps act for the organization: `arcorbis-release-please` opens, merges and publishes releases, `homelab-action-runners` registers the runners, and a project App adds new issues to the projects.
- No secret lives in a repository. Workflows read secrets from Bitwarden Secrets Manager or obtain them through identity federation.

## How work is organized

```mermaid
flowchart TB
  subgraph tracking["GitHub issues and Projects"]
    epic["Epic<br/>label epic, WSJF score"]
    milestone["Milestone issue<br/>Name #epic Mn, GitHub milestone"]
    step["Step issue<br/>in the repository that does the work"]
    board[["Project board<br/>Status and Size"]]
    epic --> milestone --> step
    step -.-> board
  end

  subgraph people["Roles"]
    owner(("Owner<br/>decides, approves, merges"))
    orchestrator["Orchestrator agent<br/>timothee-auffret-agent"]
    implementer["Implementer subagents"]
    codex["Codex<br/>steps labelled codex"]
  end

  subgraph delivery["Delivery"]
    branch["Branch type/subject<br/>stacked on develop"]
    pr["Pull request<br/>Conventional Commit title"]
    develop["develop"]
    main["main"]
    release["release-please<br/>CHANGELOG and tag vX.Y.Z"]
    branch --> pr -- "squash" --> develop -- "merge commit" --> main --> release
  end

  skills[/"arcorbis-workflow skills<br/>plan-epic, take-step, close-milestone"/]

  step -- "design, Needs decision" --> owner
  owner -- "yes in chat" --> orchestrator
  orchestrator -- "brief" --> implementer & codex
  implementer & codex -- "diff for review" --> orchestrator
  orchestrator --> branch
  pr -- "review" --> owner
  skills -. "procedures" .-> orchestrator
```

- An epic holds milestones, numbered from `M0`. A milestone holds one issue per step. Each step is one pull request, or one concept per pull request when it holds several.
- The state of an issue is its Status on the project board, its assignee and its linked pull request. No label carries a state.
- Two organization projects track the work: one for the budget application, one for the infrastructure.
- A step's design waits in Needs decision until the owner says yes. Nothing is written before.
- Tests are layered: each step tests its own code, each milestone closes with a test step, each epic closes with an end-to-end milestone.
- Agents commit and open pull requests as `timothee-auffret-agent`. The owner approves and merges.
- The `arcorbis-workflow` plugin states the shared procedures. Each repository sets its own values in `docs/workflow.md`, and its rules in `CLAUDE.md`.
- Commits follow Conventional Commits. `develop` merges into `main` by a merge commit, so release-please reads each commit and releases from `main`.
