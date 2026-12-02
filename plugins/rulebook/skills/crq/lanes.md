# Lanes

Which playbook a change takes, by the kind of change, and what the one-way-door flag adds. Read it when you pick the
playbook, or when the change turns out bigger or riskier than its playbook.

## The lanes

| lane | playbook | review lens | check |
|---|---|---|---|
| feature | [feature](playbooks/feature.md) | code + testing | full gate |
| bug | [bug-fix](playbooks/bug-fix.md) | code + testing | module |
| tests only | [small](playbooks/small.md) | testing | changed tests |
| docs only | [small](playbooks/small.md) | writing | lint |
| config or command | [small](playbooks/small.md) | code | smoke |

A request for a plan, a design or a refactor proposal with no code takes [proposal](playbooks/proposal.md), whatever
its lane. The checks are the project's own commands; a check the project does not have runs the next one up, and the
report says so.

## Picking the lane

- Take the kind from the ticket first, then check it against the diff. When they differ, such as a docs ticket that
  edits Java, move to the bigger lane and say so, because a lane picked from the title under-reviews the
  change.
- When unsure between two lanes, take the bigger one, because a review too heavy costs time and a mistake in stored
  data cannot be undone.
- A patch-level dependency bump that changes no behaviour is config. A minor or major bump is a feature.
- A change to behaviour in a docs, tests or config ticket moves it to the bug or feature lane.

## The one-way-door flag

Set the flag on any lane when the change touches stored data or a schema, a public API or event contract, or a
deploy, because a wrong step there cannot be undone. A migration that only adds a nullable column or a table nothing
reads yet does not set it; one that renames, retypes, drops or backfills does. The flag adds:

- each irreversible step listed for the person's yes;
- one more reviewer on the irreversible steps;
- the full gate as the check rung;
- a pre-mortem in the design (`planning`'s spec-review notes);
- the readiness items in the PR body ([pr-readiness.md](pr-readiness.md)).

## Skips

Skip a playbook step only on evidence, and write it as `skip: <why>`, because a skip is never a pass. A feature spec,
and any spec with the flag, ends with "How we will know it worked" (`planning`'s acceptance-criteria notes).

## Review

Walk the ticket, the todo list, the PR and its diff. Each line is a finding.

- No playbook named, or a lane lighter than what the diff touches.
- A docs, tests or config lane whose diff changes behaviour.
- A change to stored data, a schema, a public contract or a deploy with no flag.
- A flagged change with an irreversible step that has no yes, or no readiness items.
- A skipped step with no `skip: <why>`.
