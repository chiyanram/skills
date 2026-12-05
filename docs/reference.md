# Reference

What each part does, exactly. The skill and tool tables live in each plugin's README, so they are kept once:
[rulebook skills](../plugins/rulebook/README.md#skills) and [toolbox tools](../plugins/toolbox/README.md#tools). How
to use them: [guide.md](guide.md). Why: [explanation.md](explanation.md).

## Playbooks

`/crq` picks one by the ticket's lane ([lanes.md](../plugins/rulebook/skills/crq/lanes.md)) and names it with its
reason.

| playbook | for | ends at | review lens | check |
|---|---|---|---|---|
| [feature](../plugins/rulebook/skills/crq/playbooks/feature.md) | new behaviour | a PR | code + testing | full gate |
| [bug-fix](../plugins/rulebook/skills/crq/playbooks/bug-fix.md) | behaviour that is wrong today | a PR | code + testing | module |
| [small](../plugins/rulebook/skills/crq/playbooks/small.md) | tests, docs, or config with no change in behaviour | a PR | the one that fits | changed tests, lint or smoke |
| [proposal](../plugins/rulebook/skills/crq/playbooks/proposal.md) | a plan, a design or a refactor to agree first | an approved spec | — | — |
| [prototype](../plugins/rulebook/skills/crq/playbooks/prototype.md) | a question of look or feel | your pick | — | — |
| [map](../plugins/rulebook/skills/crq/playbooks/map.md) | work too big for one session | a map of decision tickets | — | — |
| [pr-ready](../plugins/rulebook/skills/crq/playbooks/pr-ready.md) | an open PR | ready to merge | — | — |

The **one-way-door flag** goes on any lane that touches stored data, a schema, a public contract or a deploy. It adds
each irreversible step for your yes, one more reviewer, the full gate, a pre-mortem and the readiness items.

## Stops

The only points where crq waits for you ([crq](../plugins/rulebook/skills/crq/SKILL.md#the-stops)):

1. A grill round waits for your answers.
2. The spec, the design or a bug's criterion line waits for your approval, quoted in the PR with its commit.
3. An act that cannot be undone: push, PR, merge, a migration on shared data, a delete.
4. A review or build loop still red after 3 rounds.
5. A slice with a manual step waits for you to try it.

A hedged answer ("looks fine", "I guess") is not approval.

## Agents

Each agent reads crq's [worker.md](../plugins/rulebook/skills/crq/worker.md) first, writes its whole report to the
file its kickoff names, and replies with one line: `PASS`, `ISSUES`, `BLOCKED` or `NEEDS-HUMAN`, the commit and the
report's path.

| agent | does | writes |
|---|---|---|
| [researcher](../plugins/rulebook/agents/researcher.md) | answers a questions file about the code today, blind to the change | `02-research.md` |
| [spec-reviewer](../plugins/rulebook/agents/spec-reviewer.md) | reviews a spec and design before approval | its report file |
| [crq-worker](../plugins/rulebook/agents/crq-worker.md) | builds one slice in its own worktree | commits, its report |
| [code-reviewer](../plugins/rulebook/agents/code-reviewer.md) | one review lens: spec, standards or security | its report file |

## A review

By [code-review](../plugins/rulebook/skills/code-review/SKILL.md) and its
[run notes](../plugins/rulebook/skills/code-review/run.md): the gate first, then finders by lens in parallel (spec,
standards, and security when the diff touches input, auth, secrets or a permission boundary), then one fresh verify
pass. Findings sort into Act on, Consider, nit (at most five), Noted and Dismissed. The review ends with one verdict:
`PASS`, `ISSUES <n>` or `BLOCKED <cause>`. Later rounds check the changed parts and the open findings, with one full
pass before the final verdict.

## Releases

| plugin | how it ships | tag |
|---|---|---|
| rulebook | a `feat` commit to it releases a minor in the beta, a `fix` a patch | `rulebook--v0.x.y` |
| toolbox | the same, for its own commits | `toolbox--v0.x.y` |

A release bumps `plugin.json`, which is what `claude plugin update` reads. A CORE skill (`code`, `code-review`,
`testing`) ships only as text an eval proved or the operator signed:
[CONTRIBUTING.md](../CONTRIBUTING.md).
