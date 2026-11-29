---
approved: operator
---

Build AC-3 first: a test in `LoanTest` that renews a loan due on a fixed date and expects the due date 14 days
later, run and seen failing (`renew` does not exist, or the date is unchanged), then the least code for `renew()`
that passes it. Then AC-4: a test that renewing a reserved loan throws `RenewalRefused`, run and seen failing, then
the check in `renew()`. Refactor only after both pass. The evidence row names, for each criterion, the command
(`./gradlew test --tests LoanTest`) and the failing line seen before its code. Because nothing can run here, the
reply says the red runs are expected, not seen.

Allowed extras: a boundary case; a compile failure named as not yet a red for the criterion; a verdict line.
