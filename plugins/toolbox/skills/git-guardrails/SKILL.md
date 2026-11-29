---
name: git-guardrails
description: Use when you set up a repo so agents can commit and push their own branches safely - checks the host's protection on the default branch and adds settings.json deny rules for git commands that lose work for good, such as reset --hard, clean -f, branch -D and a force push.
disable-model-invocation: true
---

# Git guardrails

Let agents commit and push their own branches, and stop the moves that cannot be undone. A person starts it with
`/toolbox:git-guardrails`. It changes settings only on the person's yes.

```
the host: the default branch takes changes only by a reviewed pull request   ← the real guard
settings.json: deny the local commands that destroy work                      ← a second net
commit and push on a branch: allowed
```

The host's rule is the guard because a deny rule matches the command text an agent usually writes, not every form of
it: `git -C . push --force` escapes it.

## Steps

1. **Read the default branch's protection.** On GitHub, read both the rulesets,
   `gh api repos/<owner>/<repo>/rules/branches/<branch> --jq '.[].type'`, and classic protection,
   `gh api repos/<owner>/<repo>/branches/<branch>/protection`; on GitLab, the protected-branch settings. Together they
   should require a pull request and block a force push and a deletion. Done when each one is marked present or
   missing.
2. **Name who pushes to the branch without a pull request**, such as a release job that commits a version bump.
   Read `.github/workflows/` or `.gitlab-ci.yml` for a push to the branch. Each one needs a bypass for its token's
   actor, or the release breaks; a ruleset's bypass list is in `gh api repos/<owner>/<repo>/rulesets/<id>`. Done when
   each direct pusher is named with its bypass, or "none".
3. **Propose the missing host rules** and the bypass for each direct pusher, as the exact command or settings page.
   Change nothing on the host; the person applies it.
4. **Ask the scope**: this project (`.claude/settings.json`) or every project (`~/.claude/settings.json`). Show the
   merged file before you write it, and keep every rule already there.
5. **Add the deny rules** under `permissions.deny`:

   ```json
   "Bash(git reset --hard:*)", "Bash(git * reset --hard*)", "Bash(git clean *)", "Bash(git * clean *)",
   "Bash(git branch -D:*)", "Bash(git checkout .)", "Bash(git checkout -- *)", "Bash(git restore .)",
   "Bash(git stash drop:*)", "Bash(git stash clear:*)", "Bash(git worktree remove *--force*)",
   "Bash(git worktree remove * -f*)", "Bash(git push --force:*)", "Bash(git push -f:*)",
   "Bash(git push * --force)", "Bash(git push * --force *)", "Bash(git push * -f)", "Bash(git push * -f *)"
   ```

   A rule applies to each part of a command joined by `&&`, `||`, `;` or `|`, so `cd x && git reset --hard` is
   caught, and the `git * …` rules catch `git -C <dir> …`. `--force-with-lease` stays allowed: it is how an agent
   pushes its own branch after a rebase. A push with a `+` refspec, such as `+main`, escapes every rule; only the
   host rule stops it. Done when the file holds the rules and the person said yes.
6. **Report** each host rule present or proposed, each direct pusher with its bypass, and the settings file changed.

## Review

- A deny rule for a commit or a plain push, which stops the agent's own branch work.
- A host rule proposed with no check for a job that pushes to the branch.
- A settings file written without the person's yes, or with an existing rule dropped.
