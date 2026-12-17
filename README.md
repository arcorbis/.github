# Arcorbis

Shared files of the arcorbis organization. `profile/README.md` is the organization profile. `brand/` holds the logos.

| Used for | File |
|---|---|
| Organization avatar | `brand/org/org-avatar.png` |
| Avatar on a light background | `brand/org/org-avatar-light.png` |
| Mark with name, light and dark background | `brand/org/org-lockup.svg`, `org-lockup-dark.svg` |
| One colour mark | `brand/org/org-mark-mono.svg` |
| Small sizes | `brand/org/org-favicon.svg` |
| App `arcorbis-org` | `brand/apps/app-org-planete.png` |
| App `arcorbis-release-please` | `brand/apps/app-release-manchot.png` |
| App `homelab-action-runners` | `brand/apps/app-runners-lievre.png` |
| App `arcorbis-repos-plan` | `brand/apps/app-repos-plan.png` |
| App `arcorbis-repos-apply` | `brand/apps/app-repos-apply.png` |
| Account `timothee-auffret-agent` | `brand/agent/agent-avatar.png` |

The app logos have a transparent background. GitHub fills it with the badge background colour of each App:

| App | Badge background colour |
|---|---|
| `arcorbis-org` | `#14233D` |
| `arcorbis-release-please` | `#4B2BD6` |
| `homelab-action-runners` | `#FF6B1A` |
| `arcorbis-repos-plan` | `#0A1822` |
| `arcorbis-repos-apply` | `#1F1238` |

Colours: navy `#0B1426`, white `#FFFFFF`, gold from `#E9C77B` to `#B98A3C`.

The organization SVG files are generated: run `python3 make.py` in `brand/org/`. The app and agent SVG files are edited by hand. The `arcorbis-repos` App logos are generated: run `python3 make-repos.py` in `brand/apps/`, with Pillow installed.

## Issue forms and pull request template

`.github/` holds the default issue forms and pull request template of every repository of the organization. A repository with its own `.github/ISSUE_TEMPLATE/` folder or pull request template uses its own instead.

| File | Kind | Issue type |
|---|---|---|
| `.github/ISSUE_TEMPLATE/epic.yml` | Epic | Feature |
| `.github/ISSUE_TEMPLATE/milestone.yml` | Milestone | Task |
| `.github/ISSUE_TEMPLATE/step.yml` | Step | Task, Feature for a `feat` title, Bug for a `fix` title |
| `.github/ISSUE_TEMPLATE/bug.yml` | Bug | Bug |
| `.github/pull_request_template.md` | Pull request | none |
