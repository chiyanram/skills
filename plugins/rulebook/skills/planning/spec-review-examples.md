# Spec review examples

Good / Bad pairs for the rules in [spec-review.md](spec-review.md).

### Cite today's behaviour in the design, not the spec

**Bad**
```markdown
## Design — overdue reminders

Today, loans renew automatically when no other member holds a reservation.
So the reminder job emails only members whose loan is overdue.
```
The claim has no cite, so the reviewer cannot check it. If renewal is manual, the job misses every loan due today.

**Good**
```markdown
## Design — overdue reminders

Today, loans renew automatically when no other member holds a reservation
(`loans/RenewalPolicy.java:42`, `canRenew`, on the main branch).
So the reminder job emails only members whose loan is overdue.
```
The reviewer opens line 42 and confirms the claim before the decision rests on it. The spec for this change states
the behaviour in words and names no path.

### A drifted cite is a finding, found by a check

**Bad**
```markdown
Renewal skips a loan with a reservation (`loans/RenewalPolicy.java:42`, `canRenew`).
```
```java
42  import java.time.Clock;
```
`canRenew` moved to line 58 after a refactor. The cite now points at an import, and only a reader who opens it sees
the drift.

**Good**
```text
$ sed -n 42p loans/RenewalPolicy.java | grep -c canRenew
0
$ grep -n canRenew loans/RenewalPolicy.java
58:    boolean canRenew(Loan loan) {
```
The check opens each cite's line and looks for the named symbol. Line 42 no longer holds `canRenew`, so the reviewer
reports the cite in the design as drifted, with its new line.

### Every open question names its decider, options and a recommendation

**Bad**
```markdown
## Open questions

- Should a renewal reset the overdue fine?
- Do library sites share one reservation queue?
```
Nobody owns either question. The build starts, and both are still open when it ends.

**Good**
```markdown
## Open questions

- Should a renewal reset the overdue fine? Decides: the circulation lead.
  Options: reset it; keep it. Recommended: keep it, because a renewal
  does not repay the days already late.
  Does not block: the fine stays as it is until the lead answers, and the
  rule is one setting.
```
The queue question was answered from the site configuration before approval and moved into the design. The fine
question names who decides it, the choices with a recommendation, and why building can go on.

### Name the alternative that lost, and the cost you accept

**Bad**
```markdown
## Design — overdue reminders

The reminder job runs nightly and emails every member with an overdue loan.
```
One shape and no rival. When a member asks why a reminder came a day late, the next developer "fixes" the nightly
run without knowing it was chosen.

**Good**
```markdown
## Design — overdue reminders

The reminder job runs nightly and emails every member with an overdue loan.

Alternative: send each reminder when its loan falls due. Lost because it needs a
timer per loan, which our job runner cannot hold.

Tradeoffs:
- We accept a reminder up to a day late for one nightly job and no per-loan timers.
```
The reader sees the delay was chosen, and what it bought.

### Say what happens on failure, a rerun and a crash

**Bad**
```markdown
The job selects overdue loans, sends one email per member, and marks each loan
as reminded.
```
The design is silent on a crash after the emails go out and before the loans are marked. The next run sends every
reminder again.

**Good**
```markdown
The job selects overdue loans not yet reminded today, and for each member:
1. records a reminder row keyed by (member, date), unique;
2. sends the email, passing (member, date) as the mail provider's idempotency key;
3. marks the row sent.

Failure: a send error leaves the row unsent; a rerun the same night resends it
with the same key. An unsent row from an earlier date is dropped, since that
night records a fresh one.
Twice: the unique key stops a second row, and the provider drops a second send
with the same key.
Crash halfway: an unsent row is resent with its key, so an email that already
went out is not delivered twice.
```
Each step names its failure, its rerun and its crash, so a retry needs no debugging.

### A pre-mortem names how it fails, not only that it might

**Bad**
```markdown
## Pre-mortem — move loan history to its own table

Risk: it might not scale. Mitigation: monitor performance.
```
"It might not scale" names no trigger, no chain and no sign, so nobody can watch for it or plan around it.

**Good**
```markdown
## Pre-mortem — move loan history to its own table

Failure: the copy runs while members still renew loans.
Trigger: the backfill takes longer than the release window.
Chain: renewals made during the copy land only in the old table; the old
table is dropped; those renewals are lost.
Early sign: the row counts of the two tables differ after the backfill.
Mitigation: write to both tables from the release before the backfill, and
drop the old table only after a week of equal counts.
```
Each failure has a trigger, a chain and a sign someone can check.
