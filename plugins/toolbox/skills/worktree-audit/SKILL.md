---
name: worktree-audit
description: Use when a repo has piled up git worktrees and you want to know which are safe to remove - lists each with its size, age, merge state, uncommitted work, push state, pull request and last agent session, with a suggested bucket. Read-only; it deletes nothing.
disable-model-invocation: true
---

# Worktree audit

List every worktree of a repo with the facts that decide whether it can go. A person starts it with
`/toolbox:worktree-audit`. It deletes nothing.

## Steps

1. **Run the audit**: `bash <this skill>/scripts/worktree-audit.sh [-b origin/<base>] [repo]`. It reads the paths
   from `git worktree list`, never typed by hand, because a worktree can live anywhere. Pass `-b` when pull requests
   merge into a branch other than the remote's default.
2. **Show the table** sorted by size. The bucket is advice:

   | bucket | means |
   |---|---|
   | `hold-wip` | tracked edits not committed: removing it loses them |
   | `hold-open-pr` | its pull request is open, draft or not |
   | `verify-recent-chat` | a Claude Code session named its path in the last 4 days |
   | `safe` | merged, or its pull request is closed, with no tracked edits; untracked files may remain |
   | `review` | none of the above: the person decides |

3. **Print, for each worktree the person names**, `git worktree remove <path>`, and for `scratch:N` the untracked
   files it would drop. Run nothing. Done when the person has the commands for the set they chose.

A squash-merged branch is not an ancestor of the base, so `MERGED` reads `no`; its pull request state is the signal.

## Review

- A worktree removed by this skill.
- A `hold-wip` row offered for removal without its uncommitted files named.
