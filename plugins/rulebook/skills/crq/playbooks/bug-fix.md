# Bug fix

**You own a fix for behaviour that is wrong today, proved by a test that failed for the bug's reason.**

1. Run the bug once. Write one criterion line, "<input> gives <expected>, today it gives <actual>", with the output
   under it. When an open PR or a merged commit may already fix it, run the bug on that head too, and write no second
   fix while that one holds.
2. Grill only when the expected behaviour or the cause is unclear, by `grilling` and [grill.md](../grill.md).
3. Stop 2: the person approves the criterion line. When the fix changes what a spec promises, go to
   [feature](feature.md) instead.
4. Write one test that fails for the bug's reason, by `testing`; for a hard bug, by its diagnose notes.
5. Make the smallest change that turns it green, by `code`'s verify notes.
6. Run the module check. A red check goes back to step 5, and no reviewer starts on it.
7. Review by `code-review`'s run notes, with the lens code and testing. After a fix round, run the check again before
   the next review round.
8. Open the PR by [pr-readiness.md](../pr-readiness.md) (stop 3), then go to [pr-ready](pr-ready.md).

**Stops:** the criterion line's approval, each irreversible act.

**Reply:** the report in crq's `SKILL.md`.
