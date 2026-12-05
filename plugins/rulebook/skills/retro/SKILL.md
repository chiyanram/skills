---
name: retro
description: Looks back over one or more agent sessions and writes a scrubbed report - which skills ran, what each did and why it stopped, and the findings ranked by harm, each with its owner, its proof and a fix. Files nothing unless the person names a finding to file. Use for /rulebook:retro.
disable-model-invocation: true
---

# Retro

**You own a report the person can read in two minutes and paste anywhere.** It looks back over the sessions the
person names, the current one when they name none, or the Learnings line of each crq ticket they name. It changes no
skill and no code, and files nothing on its own.

```text
sessions ──▶ skill timeline ──▶ findings ──▶ prove each ──▶ rank ──▶ scrub ──▶ report ──▶ "file 2" ──▶ issue
```

## Steps

1. **Read the sessions.** Read each whole, the part before any summary too: the harness keeps the full transcript on
   disk when the context was compacted. Read the PR threads and review comments the sessions led to. Done when each
   session is read to its end.
2. **Build the skill timeline.** One row per skill or playbook that ran: what it did, in a few words, and how it
   ended: `done`, `stopped: <which stop, waiting on whom>`, `blocked: <cause>` or `skipped: <why>`. Add a row for work
   a skill covers that ran without it. Done when every skill that loaded has a row.
3. **Find the findings.** A finding is a moment the session shows: the person corrected the work, the agent took a
   claim back, work was redone, a skill's advice was followed and proved wrong, or a turn was wasted. Look in each of
   these areas:
   - a skill's rule: misleading, missing, or a skill that loaded for the wrong work or stayed out of the right work;
   - navigation: the agent searched long for a file or fact a pointer would have given;
   - automated checks: a mistake a lint, a type, a test or a hook would have caught, or one that exists but is not
     wired;
   - standards: a mistake review should have caught and did not;
   - steering files: an `AGENTS.md` or `CLAUDE.md` line that changes nothing, or one that belongs in a check;
   - tool economy: an expensive call, a repeated read, a large output pulled into the main context;
   - information access: a log, a service or a doc the agent needed and could not reach.
   Keep a finding only when it will still hold in six months and would change what a future agent does. Done when
   every correction, retraction and redo is listed with its quote or log line.
4. **Prove each finding** with one check: open the rule and quote it, run the command, or read the file at the line,
   because a finding that reads right convinces whether or not it is true. Drop a finding the check refutes, and drop
   one an existing rule already covers that the agent missed, naming the rule. Done when each kept finding names its
   check and result.
5. **Name the owner and the fix.** The owner is one of: a skill (its section and the rule's words, quoted), the
   skills repo's tooling (the file), the project (a check or a steering line; it becomes a project ticket), the
   harness, or the agent's own mistake with no rule to change. Propose the fix at the highest level that holds: a
   script or lint, then a review check, then a rule's wording, then a new rule, because a written rule only asks.
   Give the case that would have caught it: an eval prompt in two lines and what its grader checks, or a test and its
   fixture. Done when each finding has an owner, a fix level and a case, or "no owner" with why.
6. **Rank** the findings by harm: wrong code or data first, then a wrong stop or a skipped check, then wasted turns,
   then wording.
7. **Scrub.** Quote the person's own words. Paraphrase code, file and folder names, paths, project, team and company
   names, people, hosts and data, and leave out secrets, because the report may be pasted where the session's owner
   does not control who reads it. Say at the top that the agent scrubbed it, which is not a clearance.
8. **Write the report** in the shape below: a short version in the chat, and the whole report in one file outside
   the project, at the path the person names, else `$TMPDIR/retro-<topic>.md`. In a run with no person at the
   keyboard, post it on the run's PR or ticket instead. Done when both exist.
9. **File only on the person's word.** When they say "file 2" (or several numbers), search for a twin first:
   `gh issue list -R <skills repo> --state open --search "<skill or file> <two key words>"`, where `<skills repo>`
   is the `repository` in the plugin's `plugin.json`. A match becomes a comment on it. File a skill or tooling
   finding with `gh issue create -R <skills repo> --label needs-triage`, in the issue shape below, and a project
   finding with the project's own tracker. Show each draft before you file it.

## Report shape

```markdown
# Retro: <topic, scrubbed>
Scrubbed by the agent; not a confidentiality clearance. Sessions: <how many, and the kind of work>.

## Skill timeline
| skill or playbook | what it did | how it ended |

## Findings, worst first
1. **<one line>** · owner: <skill + section, file, project, harness or agent> · fix: <level>
   Evidence: "<the person's words>" or <the log line> · Proof: <the check and its result>
   Fix: <the new wording, the script or the check> · Case: <eval prompt + grader check, or test + fixture>

## Dropped
- <a finding the proof refuted, or one an existing rule covers, and which rule>
```

## Issue shape

```markdown
Title: fix(<skill or area>): <what went wrong, at most 8 words>      (feat(...) for a missing rule)

**What happened**: <the work, paraphrased> · **Expected**: <what the person wanted>
**Owner**: <skill + section, or the file> · missing · trigger — <the rule's words, quoted>
**Evidence**: "<the person's words>" or <the log line> (<project kind, never its name>)
**Proposed fix** (<level>): <the new wording, the script, or the check>
**Case**: <eval prompt + grader check, or test + fixture>
```

## Good / Bad

**Bad**: "code skill is too strict". No owner, no quote, no proof, no case: nobody can act on it.

**Good**: "junk-test rule flags a routing swap test" · owner: testing, "Writing the test", its accessor line quoted ·
Evidence: "that test is not junk, the two ids can swap" · Proof: the rule's line, read · Fix (rule wording): "test the
routing of two inputs of one type" · Case: a service passes `orderId` and `userId` to two calls; the grader checks the
reply keeps the swap test.
