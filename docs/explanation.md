# Explanation: why it works this way

The reasons behind the shape. How to use it: [guide.md](guide.md). What each part does: [reference.md](reference.md).

## One rulebook for the writer and the reviewer

The agent that writes the code and the agent that reviews it read the same skills, so a review finding points to a
rule the writer could have read. Project values, such as commands and paths, stay in the project's own `AGENTS.md`,
because a skill that runs on every machine cannot know them.

## Short playbooks, not one long flow

crq picks one short playbook per ticket, each with 4 to 8 steps and its own stops. A long staged flow made agents run
heavy stages on light work, and its state lived in the chat. A playbook's state lives in files and in the tracker, so
a new session rebuilds its place and redoes nothing.

## The person decides; the agent does the rest

There are five stops, all where only a person can answer: what the change means, whether the spec is right, an act
that cannot be undone, a loop that will not go green, and a slice to try by hand. Everything reversible the agent
decides and reports, with the one word that reverses it. A hedged "looks fine" is not approval, because a review
that waves a spec through ships the wrong behaviour with passing tests.

## Research blind, then sort

The research before a spec is done from a questions file that does not name the change, because a helper that knows
the goal reports what supports it. After that, each pattern found is sorted as a need, a workaround or unknown, so the
plan does not copy a workaround just because it was there.

## Vertical slices

A build is planned as vertical slices: each a narrow path through every layer it needs, verifiable on its own. A plan
that goes layer by layer hides a defect until the last layer lands. You pick how slices group into pull requests,
because the reviewer's time is yours to spend.

## A review by lens, then a verify pass

The gate runs first, so a red build never costs a review. Then separate finders look through one lens each: the spec,
the standards, and security when it applies, because one finder that walks everything gives the spec less attention.
A fresh verify pass re-opens each finding's evidence before it is posted, because a finder alone either misses
findings or posts false ones. Rounds are capped at three, and later rounds look only at what changed.

## Skills load by description; a few are typed

Most skills load on their own when the task matches their description, because a subagent or another harness cannot
type a slash command. Workflow skills, such as `crq` and `retro`, are typed only, because they should run when you
choose. `make lint` checks the descriptions offline, and `scripts/trigger_eval.py` checks them with the real model.

## Small files

Each `SKILL.md` stays under 120 lines and each notes file under 12 KiB. A notes file loads whole when its pointer
fires, so a large one costs every task on its topic. Material only some tasks need goes behind a pointer.

## Proof before a release

`code`, `code-review` and `testing` are CORE: a change to them ships only with an eval run against the old text, or,
for wording only, the operator's signature. Every other skill proves a wording change by lint. The eval counts a run
only when the skill was really loaded, and an error is never scored as a fail.

## Versions in the beta

The plugins restarted at 0.1.0 as a beta: a breaking change releases a minor until 1.0. A release bumps the version
in `plugin.json`, which is what `claude plugin update` reads; the git tags are a record of each release.
