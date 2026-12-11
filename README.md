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
| Account `timothee-auffret-agent` | `brand/agent/agent-avatar.png` |

The app logos have a transparent background. GitHub fills it with the badge background colour of each App:

| App | Badge background colour |
|---|---|
| `arcorbis-org` | `#14233D` |
| `arcorbis-release-please` | `#4B2BD6` |
| `homelab-action-runners` | `#FF6B1A` |

Colours: navy `#0B1426`, white `#FFFFFF`, gold from `#E9C77B` to `#B98A3C`.

The organization SVG files are generated: run `python3 make.py` in `brand/org/`. The app and agent SVG files are edited by hand.
