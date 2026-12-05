# Code review examples

Good / Bad pairs for the six criteria in [SKILL.md](SKILL.md).

### Compare the diff with what was approved

**Bad**
```text
Review: tests pass, code is clean. No findings.
```
The spec says a reserved loan cannot be renewed. The diff has no reservation check and adds a renewal limit nobody
asked for.

**Good**
```text
Act on · LoanService.java:44 — missing: "a reserved loan cannot be renewed"
Act on · LoanService.java:51 — extra: a limit of 3 renewals is not in the spec
```
Each finding names the criterion or the extra behaviour, and its line.

### Name the consumers outside the diff and prove the fact

**Bad**
```text
Review: dueDate() now returns UTC. Callers of dueDate() should be fine. No findings.
```
"Callers of dueDate()" names no one, and "should be fine" proves nothing. The reminder job still compares the date
with local midnight.

**Good**
```text
consumers of LoanService.dueDate(), now UTC:
- ReminderJob.java:30 compares it with LocalDate.now(): a day off in zones ahead of UTC
- LoanExport.java:12 formats it as ISO-8601 with its zone: safe
proved: DueDateZoneTest runs the real ReminderJob in UTC+2; it fails
Act on · ReminderJob.java:30 — convert to the library's zone before comparing
```
Each consumer is named at its line, and the claim the change rests on is run, not argued.

### Post only what the change introduced and the author would fix

**Bad**
```text
- Consider renaming `svc` to something clearer. (LoanService.java:12)
- The fine calculation has no upper bound. (FineCalculator.java:30, not in this diff)
- This might be slow for large libraries.
```
A style wish, a problem the change did not touch, and a guess with no evidence. The one real problem gets lost.

**Good**
```text
Act on · LoanService.java:44
renew() extends a loan that has an open reservation; the approved spec
says "a reserved loan cannot be renewed". Add the reservation check.
Coverage: 12 of 14 checks applied, 2 not applicable.
```
One finding, introduced by the change, shown at its line, with the fix.

### A widened matcher needs the value to be outside the promise

**Bad**
```diff
 @Test
 void shouldTellTheBorrowerWhenALoanIsOverdue() {
     reminders.run(today);

-    verify(notifier).send(eq("Loan 7 is overdue"));
+    verify(notifier).send(any());
 }
```
The message changed, so the matcher was widened. A message about loan 8, or an empty one, now passes. The criterion
promises the loan number in the message.

**Good**
```diff
 @Test
 void shouldTellTheBorrowerWhenALoanIsOverdue() {
     reminders.run(today);

-    verify(notifier).send(eq("Loan 7 is overdue"));
+    verify(notifier).send(eq("Loan 7 is overdue since 2 May"));
 }
```
The spec's new criterion names the message, so the exact new value replaces the old one. When part of the message is
generated, an `argThat` on the promised part only, the loan number, is right.
