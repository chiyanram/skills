# Sessions

**You own what carries a ticket from one session to the next: the files, never the chat.** Read it when a session
starts on a ticket with work already done, before a session ends, or when the input is a spec, a ticket or a map that
another flow made.

## A new session

Rebuild the todo list from what is there now, because the repo and the tracker are the truth, not memory: the branch
and its `git log`, the spec and design files, the open PR and its checks, and the ticket's comments, its grill
records first. Tick each step whose output exists, start at the first one that has none, and redo nothing done.
Before a session ends, write each decision it made into the spec, the ticket or the map, because the next session
reads files, not this chat.

Keep a ticket's files in one folder, `<specs folder>/<ticket>/`, numbered by phase: `01-questions.md`,
`02-research.md`, `03-spec.md`, `04-design.md`. When two of them disagree, the higher number wins; on how the code
works today, the code wins. The folder also holds each agent's report, `<role>-<round>.md` by crq's
[worker.md](worker.md), such as `review-standards-2.md`.

## Input from another flow

A spec, a ticket or a cleared map that another flow made, such as `/grill-with-docs`, `/to-spec`, `/to-tickets` or
`/wayfinder`, is input like any ticket: take each ticket to `/crq`, one PR each. When the person approved that spec,
the feature playbook writes its grill and spec steps as `skip: approved at <link>` and quotes the approval, then
breaks the design with a `spec-reviewer` agent by `planning`'s spec-review notes before the build.
