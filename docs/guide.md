# Guide: from an idea to a pull request

How to take work from an idea, or a ticket, to a pull request that is ready to merge, with the rulebook. Install
first: [README](../README.md#quick-start). What each skill, playbook and stop does: [reference.md](reference.md). Why
it works this way: [explanation.md](explanation.md).

```text
 loose idea ─▶ grill ─▶ spec ─▶ tickets ─┐
                                          ├─▶ /crq <ticket> ─▶ playbook ─▶ PR ready to merge ─▶ you merge
 ticket ──────────────────────────────────┘
```

## 1. Start from a ticket

Type `/crq <ticket>` in the project. crq reads the ticket and the project's own files, searches for earlier work, and
names one playbook with its reason:

```text
Playbook: feature, flag off — new behaviour, no stored data touched. Say "lane small" to change.
```

Say `lane <name>` if you disagree. crq then copies the playbook's steps into its todo list and works them. It stops
only at the five stops in [reference.md](reference.md#stops); everything else it decides and reports.

For a feature, the session ends after you approve the spec. Start the build in a new session with the same
`/crq <ticket>`: it rebuilds its place from the files, not from the chat.

## 2. Start from a loose idea

Two ways, both ending in tickets that `/crq` takes:

- **With Matt Pocock's skills installed.** `/grill-with-docs` for the questions, `/to-spec` and `/to-tickets` to
  write them down, or `/wayfinder` when the work is too big for one session. Then `/crq <ticket>`: with an approved
  spec, crq skips its own grill and spec, and a `spec-reviewer` agent tries to break the design before the build.
- **With the rulebook alone.** `/crq none` and describe the idea; crq restates the goal and waits for your yes. For a
  plan with no code it takes the `proposal` playbook; for work too big for one session, the `map` playbook.

## 3. What you do during a run

| when | crq asks you | you answer |
|---|---|---|
| grill | one round of questions, each with a recommendation | yes, or your answer per question |
| spec | to approve the spec or the bug's criterion line | a clear yes; "looks fine" counts as no |
| build | to try a slice that has a manual step | the result you saw |
| PR | before a push, a PR or a merge | yes or no |
| red after 3 rounds | what to change | a direction, or stop |

## 4. Where things are kept

Each ticket gets one folder, in the specs folder your project names (crq asks once when none is named):

```text
<specs folder>/<ticket>/
├── 01-questions.md   research questions, blind to the change
├── 02-research.md    how the code works today, with need / workaround / unknown
├── 03-spec.md        the approved spec
├── 04-design.md      the design, with each slice ticked and its commit
└── review-<lens>-<round>.md   each reviewer's report
```

A later file wins when two disagree; the code wins on how things work today.

## 5. After the run

- `/rulebook:retro` reads the sessions and reports what each skill did and why it stopped, with ranked findings. It
  files an issue only when you say "file N".
- On an open PR, `/crq <ticket>` with the `pr-ready` playbook clears conflicts, threads and checks.

## Updating the plugins

After a release: `claude plugin marketplace update chiyanram`, then `claude plugin update rulebook@chiyanram`.
