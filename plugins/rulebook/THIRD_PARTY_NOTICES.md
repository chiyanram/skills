# Third-party notices

Each rulebook skill below is copied or adapted from another repo. This file is the one place in the plugin that says
where each came from, at which commit, under which licence, and what we changed. The licence texts follow.

## grilling

- Source: mattpocock/skills, `skills/productivity/grilling/SKILL.md`
- Commit: 7739eaed7f8f3915437a8def198a6d0d7206dbc7
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: none; the text is copied word for word.

## writing

The skill copies no file. Its rules are written here, in our words, from the sources below.

- Source: humanlayer/humanlayer, `.claude/skills/asd-ste100/SKILL.md` (asd-ste100)
- Commit: d8197bab07017a2e2bef91bc25b2ebec6a4575b4
- Licence: Apache-2.0, Copyright 2025-2026 QueryTale, Inc. d/b/a HumanLayer
- Changes: no file copied. The sentences notes take one word for one meaning, the active voice, one instruction per
  sentence, the sentence limits (20 words in a procedure, 25 in a description), noun clusters of three words at most,
  whole sentences with their articles, a list for three or more steps, a domain term defined once, and a rewrite that
  keeps every condition and leaves compliant text alone. Left out: one part of speech per word, simple tenses only,
  the paragraph limit and the before-and-after output table.

- Source: cursor/plugins, `pstack/skills/unslop/SKILL.md`, `pstack/skills/technical-writing/SKILL.md` and
  `pstack/skills/poteto-mode/playbooks/authoring-a-skill.md` (pstack)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied, and no rule numbers. From unslop: one hedge per claim, no praise opener or chatbot close,
  no adverb padding or metaphor; its word list and filler phrases became the repo's `check_words.py` lint, not skill
  text. From technical-writing: cut words that do no work, fix a sentence another way when a rule makes it worse, the
  real symbol, the mechanism, "you" in the present tense, steps as commands with the condition first, link text,
  "it" and "only" placement, and the four modes in the modes notes. From authoring-a-skill: keep only prose that
  changes a decision.

- Source: mattpocock/skills, `skills/productivity/writing-for-agents/SKILL.md`
- Commit: 321658273cb1d20b76026717d027d505790106d4
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: no file copied. It takes the negation rule as "say the positive target", and the no-op test as "delete a
  sentence that changes no decision".

- Source: addyosmani/clarity, `SKILL.md` and `references/medium.md`
- Commit: e27ceeff60368cf6966b4ea00a5b9b36418ee9a0
- Licence: MIT, Copyright (c) 2026 Addy Osmani
- Changes: no file copied. The pages notes take three ideas: structure follows the reader's task, not a default
  template; the page stops on its last useful line; and a message puts its request, decision or update first, with
  its owner and next action. Left out: the co-write, rewrite and lint modes, the long-form and medium tables, and the
  prose scripts.

- Source: addyosmani/agent-skills, `skills/documentation-and-adrs/SKILL.md` (documentation-and-adrs)
- Commit: 39b723ceebf81474d0557c1fecd01eddab585563
- Licence: MIT, Copyright (c) 2025 Addy Osmani
- Changes: no file copied. The project-docs notes take "match the existing convention first": a new ADR continues
  the folder, numbering and headings the repo already uses. Left out: the ADR template, the comment, API, README and
  change-log sections, the prose review and the drift check.

## crq gh notes

- Source: humanlayer/humanlayer, `.claude/skills/better-github-skill/SKILL.md` (its Gotchas list)
- Commit: 8e1e3f159a78d7c81f6e1abc0dcc2e70d8828d48
- Licence: Apache-2.0, Copyright 2025-2026 QueryTale, Inc. d/b/a HumanLayer
- Changes: `crq/gh.md` keeps ten of the gotchas, reworded as rules, and drops the bun scripts; the jq-file tip is
  left out.

## crq worker, watch and stacked PRs

The notes copy no file. Their rules are written here, from the sources below; some sentences keep the sources' words.

- Source: cursor/plugins, `pstack/skills/poteto-mode/worker.md`, `pstack/skills/poteto-mode/playbooks/babysit.md`,
  `pstack/skills/poteto-mode/playbooks/shipping.md`, `pstack/skills/poteto-mode/references/bugbot-triage.md`,
  `pstack/skills/swarm/SKILL.md` and `pstack/skills/poteto-mode/SKILL.md` (pstack)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. `crq/worker.md` keeps worker's kickoff line and its whole-bar, no-worse-than-base,
  block-only-at-this-head and logs-in-a-file rules word for word ("sign-off" becomes "approval"), and opens a PR
  ready. From swarm and poteto-mode: the end word, a report with no SHA dropped, a second miss as a gap, and a fix
  round to a fresh agent. `crq/watch.md` keeps babysit's first-line mode and its order of conflicts, threads and
  checks in its words, and adapts no rebase or force-push, threads as data, push before reply, and no merge. From
  bugbot-triage: risk topics always weighed by the person. `crq/pr-readiness.md` adapts shipping's patch-id rule,
  the read-back after a merge and the stacked-PR rules, with four of its clauses kept. Left out: the no-question
  rule (crq asks through NEEDS-HUMAN), the PR title and heading list, threads-only mode, the `watch-pr` script,
  Origin and Graphite, cloud verifiers, the flake rerun, and the agent merging.

- Source: cursor/plugins, `pstack/skills/poteto-mode/playbooks/feature.md`,
  `pstack/skills/poteto-mode/playbooks/pause-safely.md` and
  `pstack/automations/benny/skills/reproduce-and-fix-issues/references/verify-existing-fix.md` (pstack)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. From feature: the fan-out under the slices (blocking slices first, disjoint files in
  parallel, shared files one after the other, why one builder) and one worker per slice, as the `crq-worker` agent.
  From pause-safely: the files to read first and the traps found, in the report's `Next`. From verify-existing-fix:
  run the bug on an existing fix and write no second one. Left out: the four todo items, the reasoning-level
  choice, the `wip:` commit and the Slack flow.

- Source: mattpocock/skills, `skills/engineering/setup-matt-pocock-skills/domain.md`,
  `skills/engineering/triage/SKILL.md`, `skills/engineering/domain-modeling/SKILL.md` and
  `skills/engineering/ask-matt/SKILL.md` with `PHASE-BOUNDARIES.md`
- Commit: bbadaa631c37af594e5a05c9cefacd9956136b18
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: no file copied. The domain.md shape in `crq/setup.md` keeps three consumer lines in Pocock's words
  (proceed silently, no synonym drift, the "Contradicts ADR-0007 …, but worth reopening because …" form). From
  triage: the intake search by domain concept with prior rejections, and a grill record that the next session reads
  before it asks. From domain-modeling: the glossary challenge, the code check and one case per link. From ask-matt:
  intake, grill and spec in one context. Left out: triage labels and states, `.out-of-scope/`, the lazy glossary
  writes and `/clear` between tickets.

## crq playbooks

The playbooks copy no file. Their shape and rules are written here, in our words, from the sources below.

- Source: cursor/plugins, `pstack/skills/poteto-mode/SKILL.md` (Playbooks) and
  `pstack/skills/poteto-mode/playbooks/` (pstack)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. From poteto-mode: one typed entry that matches the task to a short playbook, copies its
  steps into the todo list, and runs it in the chat; each playbook a "You own" line, a few steps that point to
  skills, and a reply. Left out: the 22 playbook titles, figure-it-out, the Cursor tools and the principles index.

- Source: addyosmani/agent-skills, `.claude/commands/build.md` and `.claude/commands/spec.md`
- Commit: e997ac5b9a74eab332d5e9793bb38a38c8cfdd74
- Licence: MIT, Copyright (c) Addy Osmani
- Changes: no file copied. From build: a hedged answer is not approval, a clean `git status` before work, and staging
  only the files a step touched. Left out: the `auto` mode, `SPEC.md` and `tasks/` files, and the persona fan-out.

- Source: mattpocock/skills, `skills/engineering/ask-matt/SKILL.md`, `skills/engineering/wayfinder/SKILL.md` and
  `skills/engineering/prototype/SKILL.md`
- Commit: fe3b143
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: no file copied. From ask-matt: a small change built in the same conversation, and a map that ends in a
  spec, never in code. From wayfinder: the destination first, a breadth-first grill, one decision per session. From
  prototype: throwaway variants on their own branch, never merged. Left out: `/handoff`, triage and the setup skill.

## chief-of-staff

The skill copies no file. Its rules are written here, in our words, from the sources below.

- Source: mattpocock/skills, `skills/in-progress/chief-of-staff/SKILL.md` (chief-of-staff)
- Commit: 49dd158d1076134a641b33efb035946536778336
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: no file copied. It takes the picture rebuilt from the tracker on each run, a problem seen on two or more
  tickets turned into a proposed ticket, and a decision line that points at its ticket instead of copying it. Left
  out: schedules, all work in subagents, the data sources, and the improvement search on every message.

- Source: mattpocock/skills, `skills/engineering/wayfinder/SKILL.md` (wayfinder)
- Commit: 49dd158d1076134a641b33efb035946536778336
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: no file copied. It takes plan, do not build, with the build handed to `crq`; a ticket named with its
  context, not a bare number; the assignee as the claim; the frontier as open, unblocked and unclaimed tickets; and a
  second read of the tracker before a next move, because other sessions edit it. Left out: the map issue and its
  sections, ticket types, research subagents, the fog of war and out of scope.

- Source: cursor/plugins, `pstack/skills/recall/SKILL.md` (recall)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. It takes routing a one-ticket request away, naming the scope read, sweeping the tracker
  and PRs inline, one status tag per item from a command run this turn, at most five items, one next move, and
  cutting detail before items. Left out: the transcript mining, the subagent fan-out and the chat-history sources.

## planning

The skill copies no file. Its notes are written here, from the sources below; a few clauses keep the sources' words.

- Source: mattpocock/skills, `skills/engineering/wayfinder/SKILL.md` (wayfinder)
- Commit: 49dd158d1076134a641b33efb035946536778336
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: no file copied. The maps notes take the map as one ticket with a destination, a one-line gist per closed
  decision, open tickets found by query, questions not yet clear and out of scope; decision tickets of four types,
  one question each, closed with their answer as a comment; and a grill ticket the agent never answers. They use our
  own labels from the tracker file, the blocker rule of the program-design notes and the tickets that `crq` builds.
  Left out: the `wayfinder:` labels, research subagents and their branches, and the rule of one ticket per session.

- Source: cursor/plugins, `pstack/skills/architect/SKILL.md`, `pstack/skills/poteto-mode/playbooks/refactoring.md`,
  `pstack/skills/interrogate/SKILL.md`, `pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md`
  and `pstack/skills/principle-make-operations-idempotent/SKILL.md` (pstack)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. From architect: two shapes before a choice, picked by one owner per piece of state, one
  way per task and the caller knowing least (its words), and a redesign when a workaround repeats. From
  refactoring: the pin ("a type check or lint is not a pin"), the trace it shortens, and no compatibility shim.
  From interrogate: proven or cited. From separate-before-serializing: own key per writer before a lock. From
  idempotent: fails, runs twice, crashes halfway. Left out: arena, statechart and the agent fan-outs.

- Source: cursor/plugins, `pstack/skills/how/SKILL.md` and `pstack/skills/why/SKILL.md` (pstack)
- Commit: 2776ddd2355d6d6c8747d3964600f28daf62f049
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. `spec-review.md` takes the research of flow and reason, with one helper, or two to four
  and a joiner. Left out: the rest of both skills.

- Source: mattpocock/skills, `skills/engineering/domain-modeling/SKILL.md`, `skills/engineering/prototype/SKILL.md`
  and `skills/engineering/to-tickets/SKILL.md`
- Commit: bbadaa631c37af594e5a05c9cefacd9956136b18
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: no file copied. It takes the ADR test in its words (hard to reverse, surprising without context, a real
  trade-off), the throwaway prototype on its own branch that prints its state, and tickets published blockers first
  with a "Blocked by" line. Left out: the ADR file format, UI prototypes and `.scratch/`.

- Source: humanlayer/skills, `plugins/rpi/skills/rpi/references/create-research-questions/process.md` and
  `plugins/rpi/skills/rpi/references/create-research/process.md` (rpi)
- Commit: 4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329
- Licence: MIT, Copyright (c) 2026 HumanLayer
- Changes: no file copied. It takes neutral research questions with the wanted change kept out of them, and a
  heading that states the finding, not the topic, with our own example. Left out: the rpi documents and phases.

## code

The skill copies no file. Its rules are written here, from the sources below; some clauses keep the sources' words.

- Source: cursor/plugins, `pstack/skills/typescript-best-practices/SKILL.md` and
  `pstack/skills/principle-type-system-discipline/SKILL.md` (pstack)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. The notes take variants as a union with a `kind` literal instead of optional fields, a
  branded type per id or unit made by a checking guard, a guard that checks every field its name claims, the
  non-empty tuple where a plain array forces a `!` or a cast, and types derived from a schema library or with
  `Pick`, `Omit` and `ReturnType`. Left out: the narrowing order, the even-length and range shapes, and the rest of
  its table.

- Source: mattpocock/skills, `skills/misc/migrate-to-shoehorn/SKILL.md` (migrate-to-shoehorn)
- Commit: bbadaa631c37af594e5a05c9cefacd9956136b18
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: no file copied. The notes take "partial test data from a typed helper such as `fromPartial`, never
  `as`". Left out: the migration steps and `fromAny`.

- Source: cursor/plugins, `pstack/skills/blast-radius/SKILL.md`, `pstack/skills/interrogate/SKILL.md` and
  `pstack/skills/poteto-mode/playbooks/bug-fix.md` (pstack)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. `code-review/run.md` takes the evidence grade and "convinces whether or not it is true", and
  `verify.md` takes "a wrong surface is not a pass". Left out: the adversary fan-out and its worktrees.

- Source: mattpocock/skills, `skills/engineering/code-review/SKILL.md`, `skills/engineering/codebase-design/SKILL.md`
  and `skills/engineering/setup-matt-pocock-skills/domain.md`
- Commit: bbadaa631c37af594e5a05c9cefacd9956136b18
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: no file copied. From code-review: a smell reported as "possible <smell>", a documented repo rule over the
  baseline, skip what tooling enforces, and "no honest name" as a design finding, that clause kept. From
  codebase-design: the deletion test for a pass-through. From domain.md: read the project's standards before a
  review. Left out: the two parallel sub-agents, the spec search and the smell table.

- Source: bmad-code-org/BMAD-METHOD, `skills/bmad-review/references/lens-verification-gap.md` and
  `skills/bmad-review/references/lens-edge-case-hunter.md` (bmad-review)
- Commit: 022be9314e4facd16826104a9f8033e1c5ed4fdc
- Licence: MIT, Copyright (c) 2025 BMad Code, LLC
- Changes: no file copied. `code-review/SKILL.md` takes the smallest realistic regression per changed behaviour, with its
  examples (a branch inverted, a default dropped, a field left out) and the assertion that fails on it, and the
  removed-guard check: the behaviour each removed chunk carried and where the change puts it back or retires it.
  Left out: the lens structure, the Demonstration format and the missing-adoption test.

- Source: addyosmani/agent-skills, `skills/security-and-hardening/SKILL.md` (security-and-hardening)
- Commit: 301b02b12bff98e4688e6984af6556802322bbde
- Licence: MIT, Copyright (c) 2025 Addy Osmani
- Changes: no file copied. `security.md` takes model output as untrusted input, checked against a schema before it
  reaches SQL, a shell, `innerHTML` or a path, with permissions enforced in code. Left out: the OWASP LLM numbering
  and the RAG and token-cap items.

- Source: addyosmani/agent-skills, `skills/constraint-driven-development/SKILL.md` (constraint-driven-development)
- Commit: 39b723ceebf81474d0557c1fecd01eddab585563
- Licence: MIT, Copyright (c) 2025 Addy Osmani
- Changes: no file copied. `code-review/SKILL.md` takes the floor guard from "Guard the bar itself": a script that reads the
  diff and fails the moves that lower the bar, such as a deleted or skipped test, an assertion removed from a test
  that stays, a new suppression and an empty `catch`. Left out: the CONSTRAINTS.md contract, the interview and its
  default thresholds, the ratchet and the reference script.

- Source: rrezartprebreza/spring-boot-skills, `skills/spring-boot-4/spring-security-jwt/SKILL.md`
- Commit: b90c3dbd9699c0d0bfb81660c857ef58262168e6
- Licence: MIT, Copyright (c) 2026 Rrezart Prebreza
- Changes: no file copied. `security.md` takes a new refresh token on every use with the old one revoked. Left out:
  the example code and the token-family store.

## testing

The skill copies no file. Its rules are written here, from the sources below; some sentences keep their words.

- Source: cursor/plugins, `pstack/skills/principle-test-behavior-not-implementation/SKILL.md`,
  `pstack/skills/principle-fix-root-causes/SKILL.md`, `pstack/skills/principle-attack-the-premise/SKILL.md`,
  `pstack/skills/tdd/SKILL.md` and `pstack/skills/poteto-mode/playbooks/bug-fix.md` (pstack)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. It takes the two imagined edits, the legitimate-state question and the cheap always-on
  signal nearly in pstack's words; the premise written as one sentence and tested before the fix; every line traced
  to evidence; and no new test over a junk one. `diagnose.md` takes driving the surface yourself. Left out: the
  two-failed-fixes trigger, subagent delegation and the Cursor control skills.

- Source: mattpocock/skills, `skills/engineering/diagnosing-bugs/SKILL.md` (diagnosing-bugs)
- Commit: bbadaa631c37af594e5a05c9cefacd9956136b18
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: no file copied. `diagnose.md` keeps its order and several of its sentences: redact with `<REDACTED>`, a
  red loop before any theory, the loop ladder in Java rungs, tighten, raise a flaky rate, the three asks when no
  loop can be built, minimise until load-bearing, 3 to 5 ranked hypotheses as predictions, one variable per probe,
  `[DEBUG-…]` tags, and done when green and the tags are gone. Left out: the HITL script, showing hypotheses to the
  user first, and the post-mortem.

- Source: obra/superpowers, `skills/test-driven-development/writing-good-tests.md` (test-driven-development)
- Commit: 22f0b463e7a5e579904dd6211a520321035526f7
- Licence: MIT, Copyright (c) 2025 Jesse Vincent
- Changes: no file copied. The skill's opening line keeps the clause "a test earns its place by". Left out: the rest.

- Source: openclaw/openclaw, `.agents/skills/test-audit/SKILL.md` and `references/audit.md` (test-audit)
- Commit: 3195fba90643c3897c538f2f6891c405331bee9c
- Licence: MIT, Copyright (c) 2026 OpenClaw Foundation
- Changes: no file copied. The skill takes the questions before a test (its contract, a bug that turns it red, why
  no test catches it already, one owning seam); the bug test kept at one seam; the junk list (no assertion, a
  self-compare, a copied enum or registry list, a source grep, an expected value from the code, a mock that
  implements what it asserts, a contract proven again at another layer); and "prove a test is junk before you
  delete it". Left out: the campaign ledger, the orphan-export check, capability flags, and source inspection kept
  when it survives a refactor.

## retro

The skill copies no file. Its rules are written here, from the sources below; one sentence keeps reflect's words.

- Source: cursor/plugins, `pstack/skills/reflect/SKILL.md` (reflect)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. It takes the keep test (a gap that will still hold in six months and would change what a
  future agent does, with SHAs, versions and counts left out) nearly in reflect's words, and the three-list report,
  renamed Filed, Rejected and No owner. Left out: the edit of the skill itself, the Backlog list and the copy under
  `.cursor/skills/`.

- Source: mattpocock/skills, `skills/engineering/retro/SKILL.md` (retro)
- Commit: bbadaa631c37af594e5a05c9cefacd9956136b18
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: no file copied. It takes retro's areas (navigation, automated checks, standards, steering files, tool
  economy, information access), a "project" owner for a check the project lacks or has unwired, a steering line that
  changes nothing, and findings shown in order of severity, filed only when the person asks. Left out: the
  implementation-versus-review note and the file guide.

## agent

The skill copies no file. One rule is written here from the source below.

- Source: anthropics/skills, `skills/claude-api/shared/tool-use-concepts.md` (claude-api)
- Commit: 2c5958ecac7cee2b583967a2c4981d0f4a75c579
- Licence: Apache-2.0, Copyright 2026 Anthropic, PBC.
- Changes: no file copied. `adapter.md` keeps one clause, that truncated arguments parse as a valid partial object,
  as the reason to run tool calls only from a reply that stopped for a tool call. This line is the notice of change
  that Apache-2.0 §4(b) asks for; the source has no NOTICE file.

## MIT License

Applies to every MIT section above, each with its own copyright line:

- Copyright (c) 2026 Lauren Tan
- Copyright (c) 2026 Matt Pocock
- Copyright (c) 2026 HumanLayer
- Copyright (c) 2025 BMad Code, LLC
- Copyright (c) 2025 Addy Osmani
- Copyright (c) 2026 Rrezart Prebreza
- Copyright (c) 2025 Jesse Vincent

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Apache License 2.0

Applies to the anthropics/skills source of `agent` (Copyright 2026 Anthropic, PBC.), and to the asd-ste100 source of
`writing` and the source of `crq gh notes`, whose NOTICE reads:

```text
HumanLayer
Copyright 2025-2026 QueryTale, Inc. d/b/a HumanLayer

This product is licensed under the Apache License, Version 2.0 (see LICENSE).
```

```text

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS
```
