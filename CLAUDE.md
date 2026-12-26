# Repository rules

## Git

- Identity: an agent commits as `timothee-auffret-agent <334377294+timothee-auffret-agent@users.noreply.github.com>`; the owner commits as `Timothée Auffret <98650963+timothee-auffret@users.noreply.github.com>`. Author equals committer. An agent checks `git config --get user.email` before its first commit.
- Every agent commit ends with the trailer `Co-authored-by: Timothée Auffret <98650963+timothee-auffret@users.noreply.github.com>`.
- Conventional Commits in English: `type(scope): subject`, imperative, lower case, no final period. The body states what was wrong, then what changed; it is written to a file and passed with `-F`.
- Changes reach `main` by squash of an approved pull request; the owner merges, or an agent with their yes. There is no release and no CI.

## Prose

Short, plain declarative sentences. No narration, no metaphor, no first or second person, no history.

## Secrets

- The repository is public. No secret, token, key, host name or address in it.

## Organization files

- The issue forms and the pull request template are the defaults of every repository without its own. A change reaches all of them.
- `profile/README.md` loads the logos from `main`. A renamed or moved logo changes the profile too.
- The SVG files of `brand/org/` and the `arcorbis-repos` App logos are generated: change the script, then run it, as `README.md` states.
