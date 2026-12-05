# Third-party notices

Each toolbox skill below is copied or adapted from another repo. This file is the one place in the plugin that says
where each came from, at which commit, under which licence, and what we changed. The licence texts follow. A skill
written in this repo has no source to name; it is listed under [Written here](#written-here) instead.

## correct

- Source: cursor/plugins, `pstack/skills/correct/SKILL.md` (pstack)
- Commit: 2776ddd2355d6d6c8747d3964600f28daf62f049
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: it proposes each fix and commits only what the operator approves; it leaves sharing commits to the operator;
  it also reads the traces of agent runs and finds the turns they waste, with a table of waste kinds; it ends with a
  `caught:` line.

## deslop

- Source: cursor/plugins, `pstack/agents/comment-sicko.md` and `pstack/skills/principle-fix-root-causes/SKILL.md` (pstack)
- Commit: 2f87c854fe3e2fcda44ca86b46ede35aad3c46b7
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: written here; it takes only the comment keep-list and the `MUST KILL` flag from comment-sicko, without its
  persona, and the "is the triggering state legitimate?" test from principle-fix-root-causes.

- Source: cursor/plugins, `pstack/skills/no-comments/SKILL.md` (pstack)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. It takes step 5, "offer the cheapest type, runtime, test or CI lint" for a constraint
  comment, then encode and delete on a yes. Left out: the agent spawn, the reruns and the report format.

## explain-pr

- Source: pbabu0192/pr-explain-skill, `SKILL.md`, `GUIDE.md` and `BUILDER.md` (its t2pr v1.24.2 copy)
- Commit: d2fdc7cce6f32441f042c466b4aeaf729fa28402
- Licence: none found in that repo, so its method only, rewritten. None of its text, scripts, styles or page is copied.
- Also from: humanlayer/skills, `plugins/show-me/skills/show-me/SKILL.md` at 4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329,
  MIT, Copyright (c) 2026 HumanLayer (the call, file and component tree views); mattpocock/skills,
  `skills/engineering/pr/SKILL.md` at bbadaa631c37af594e5a05c9cefacd9956136b18, MIT, Copyright (c) 2026 Matt Pocock
  (trees drawn as `diff` blocks; the door and the proof of each change); cursor/plugins, `pstack/skills/ketchup/SKILL.md` at
  b7b93c36be9bcc36a74db438e0fd385d660bc559, MIT, Copyright (c) 2026 Lauren Tan (the size limits for a picture), `ketchup-video` (one picture changed from chapter to chapter) and `statechart` (a
  state diagram for states), at the same commit;
  mattpocock/skills, `skills/engineering/teach/SKILL.md` at bbadaa631c37af594e5a05c9cefacd9956136b18, MIT
  (answers folded for recall), and `skills/productivity/wait-what/SKILL.md` (re-pitch an answer that did not land). The idea of before and after in one layout is from ampcode/official-plugins,
  `skills/explaining-code/SKILL.md` at 0884fcce7ba8e1cae3e19b228b8a34f6787c84fd, no licence found, so written in our
  words.
- Changes: typed-only; GitHub pull requests and GitLab merge requests; the explanation is `explain.md` in the reader's
  folder, with no HTML page, no background builder and no page questions, so it needs only `gh` or `glab`; follow-ups
  are answered in the chat; pictures are chosen by what the reader compares, in `views.md`.

## git-guardrails

- Source: mattpocock/skills, `skills/misc/git-guardrails-claude-code/` (SKILL.md and `scripts/block-dangerous-git.sh`)
- Commit: 321658273cb1d20b76026717d027d505790106d4
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: written here from its list of commands that lose work; it uses settings.json deny rules in place of the
  hook script, allows commit and push on a branch, and first checks the host's protection on the default branch.

## loop-me

- Source: mattpocock/skills, `skills/in-progress/loop-me/SKILL.md` (in progress upstream)
- Commit: 4ae2317ddb22b046e26455e4f9c9b3aaaf62212d
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: it loads the rulebook's `grilling` skill; one question at a time, in plain words.

## diagram-brief

- Source: osmangoninahid/mermaidiff, `skill/SKILL.md` and `skill/format.md`
- Commit: 688dd59c25f94867e6b611f2d5391b7864395a2c
- Licence: MIT, Copyright (c) 2026 Osman Goni Nahid
- Changes: its method only, rewritten: a `diff` call tree instead of a coloured sequence diagram, with proof,
  message vs diff, callers and may-break parts. None of its text, code, collector or viewer is copied.

## software-factory

- Source: mattpocock/skills, `skills/in-progress/software-factory/` (`SKILL.md` and its surveys; in progress upstream)
- Commit: bbadaa631c37af594e5a05c9cefacd9956136b18
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: none; copied as written, and typed-only upstream.

## onboard

- Source: mattpocock/skills, `skills/engineering/setup-matt-pocock-skills/SKILL.md`
- Commit: 697d4ce9742da558fd1ba6697c8e9775e2e302dd
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: its method only, rewritten (explore, show a draft, write one block in place in the file that exists). It
  writes the rulebook's block (commands, stack notes, codebase health), not the issue tracker, labels or domain docs.

## create-verification-skill

- Source: cursor/plugins, `pstack/skills/create-verification-skill/` (`SKILL.md` and `references/feature-map-example/`) (pstack)
- Commit: bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: the generated skill goes in `.claude/skills/verify-<app>/`, not the Cursor folder; it names the maintenance tool
  as `/toolbox:maintain-verification-skill`. The feature-map example is copied as written.

## maintain-verification-skill

- Source: cursor/plugins, `pstack/skills/maintain-verification-skill/SKILL.md` (pstack)
- Commit: bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: a "changed" pass ends in one commit made with the operator's yes, and the operator pushes it and opens the
  PR, where the source ships a PR itself; `.claude/skills/verify-*/` paths, not the Cursor folder.

## improve-architecture

- Source: mattpocock/skills, `skills/engineering/improve-codebase-architecture/SKILL.md`, and the words of `skills/engineering/codebase-design/SKILL.md`
- Commit: 7739eaed7f8f3915437a8def198a6d0d7206dbc7
- Licence: MIT, Copyright (c) 2026 Matt Pocock
- Changes: a Markdown report outside the repo instead of an HTML page; a short word list instead of the vocabulary
  skill; the explorer starts by crq's worker notes; writes to the glossary and decision records only on the person's
  yes; it ends with a refactor-first ticket and its pin.

## arena

- Source: cursor/plugins, `pstack/skills/arena/SKILL.md` (pstack)
- Commit: dd24b6707267cd89c6621c4efc6fa91a1d0666ec
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: the judge is a different model wherever the harness offers one, not always another vendor; no model list
  from a Cursor file; candidates start by crq's worker notes; it verifies by code's verify notes.

- Source: cursor/plugins, `pstack/skills/poteto-mode/playbooks/eval.md` (pstack)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: no file copied. It takes two of the blinding rules: no test words and no hint of other candidates in what a
  candidate sees, and a judge that sees plain labels, never model names. Left out: the rest of the eval playbook.

## worktree-audit

- Source: cursor/plugins, `pstack/skills/poteto-mode/scripts/worktree-audit.sh` and `playbooks/worktree-cleanup.md` (pstack)
- Commit: d42aff08aa58965d2735c4ead61a9af82b89d0d0
- Licence: MIT, Copyright (c) 2026 Lauren Tan
- Changes: the script reads Claude Code sessions in place of Cursor transcripts and drops the `origin` CLI; the skill
  keeps the playbook's buckets and read-only audit, and prints removal commands in place of running them.

## Written here

- `break-design`
- `research-change`
- `weigh-source`

## MIT License

Applies to every copied section above, each with its own copyright line:

- Copyright (c) 2026 Lauren Tan
- Copyright (c) 2026 Matt Pocock
- Copyright (c) 2026 Osman Goni Nahid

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
