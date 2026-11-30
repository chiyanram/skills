# Pages

The shape of a page in an issue tracker or a wiki: a ticket, a bug report, a decision page, a runbook or a design
page. Read it when you write or review one, or a comment or status update on one.

## The job of the page

- Name the reader, what they do after they read, and the one fact the page exists to give them. When you cannot name
  that fact, ask the author for it. More sections do not fill the gap.
- Put that fact, request or decision in the title and the first line. A tracker reader reads those two, and opens
  the rest of the page only when they act on that fact.
- Let the reader's task set the structure, not a default template. Add a section only for a part the reader jumps
  to. A page that fits on one screen needs no section heading.
- Stop at the last line the reader needs. An overview that repeats the title adds reading and no fact. So do a
  summary that repeats the page and a list of next steps with no owner.
- When the team has a template, fill its fields and add no section to it, because readers look for the fields where
  the template puts them.
- When a fact changes, edit the description in place. An "UPDATE:" line or a comment that corrects the description
  makes the reader merge two versions to find the current one.

## Each page kind

| kind | first line | then, in this order | leave out |
|---|---|---|---|
| ticket | the change, and who gets it | why, in one or two sentences; a link to the spec's acceptance criteria, or, for a chore or a bug no spec owns, the criteria as checks; what is out of scope; links | how to build it, unless a constraint allows only one way |
| bug report | what fails, where, and since which version | steps to reproduce; expected and actual result; the environment; the few log lines that show the failure | a second problem: file it as its own report; a cause you have not proved, unless you mark it as a suspect |
| decision page | the decision, its status (proposed, accepted or superseded), and who made it | the context and constraints; each option and why it lost; the consequences | the story of the meeting; a rewrite of an accepted decision: mark it superseded, and link the page that replaces it |
| runbook | the symptom it fixes | the check that confirms the symptom; numbered steps, each with its expected result; how to roll back; who to call | the why beyond one clause per step: link the design page |
| design page | the problem and the proposal, in two sentences | the constraints; the design; the options you rejected; the risks and open questions, each with an owner | a tutorial of the technology; full code listings |

A runbook is a how-to and a design page is an explanation, by the [modes notes](modes.md). Write acceptance criteria
by `planning`'s acceptance-criteria notes.

## Format

- Write a reason as a sentence. A bullet list drops the "because" between two facts.
- Use a table only for data on two axes, such as options against criteria. Items that each have one property are a
  list.
- Bold only the one term in a section that the reader scans for, or a warning. Bold on every line marks nothing.
- Use a status icon or emoji only where the team's template has one.
- Link the source of a fact, such as the ticket, the dashboard or the commit, and do not paste it. Paste a log only
  as the lines that show the failure.
- In a comment or a status update, put the request, decision or update first, then its owner and the next action.

## Good / Bad

### The first line gives the failure

**Bad**
```markdown
## Overview
This ticket is about an issue with renewals.
## Background
- **Renewals** are an important feature for members.
- **Issue:** some renewals seem to fail.
## Summary
Renewals are failing and should be fixed.
```
Three sections and no fact. The reader cannot reproduce the failure or tell when it started.

**Good**
```markdown
Renewal returns 500 when the member has a held reservation, since 4.12.0.

1. Sign in as a member with one loan and a reservation on another title.
2. Renew the loan.

Expected: the loan is renewed. Actual: HTTP 500, and the loan keeps its old due date.
Environment: staging, 4.12.0, Chrome 131.
Log: `NullPointerException at RenewalService.renew(RenewalService.java:88)`
```
The first line gives what fails and since when, and the steps reproduce it.

## Review

Walk every page that the change adds or edits. Each line is a blocker unless marked (warning).

- A title or first line that does not give the page's fact, request or decision.
- A section that repeats the title, an overview or summary that repeats the page, or next steps with no owner.
- A section that the page kind does not hold, a missing one, or text from the kind's "leave out" column, such as a
  bug report with no steps to reproduce or with a second problem.
- A section added to the team's template.
- An "UPDATE:" line or a correcting comment where the description could be edited, or an accepted decision rewritten
  in place.
- A comment or status update that does not start with its request, decision or update.
- A pasted source where a link would do, or a whole log where the failing lines would do.
- A cause stated as fact that no one proved.
- A section heading on a page that fits on one screen. (warning)
- A reason written as bullets, a table of one-axis data, bold on more than one term per section, or an emoji the
  team's template does not use. (warning)
