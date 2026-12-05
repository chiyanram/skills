# Small

**You own a change that keeps behaviour as it is: tests only, docs only, or config or command.**

1. Read the diff you will make. When it changes behaviour, go to [bug-fix](bug-fix.md) or [feature](feature.md), and
   say so. A patch-level dependency bump that changes no behaviour is config; a minor or major bump is a feature.
2. For tests or config, ask only what blocks the build. For docs, ask nothing.
3. Make the change.
4. Run the check that fits: the changed tests, the lint, or the smoke test. A red check goes back to step 3, and no
   reviewer starts on it.
5. Review by `code-review`'s run notes, with the lens that fits: testing for tests, `writing` for docs, code for
   config. A docs-only change needs only the find pass.
6. Open the PR by [pr-readiness.md](../pr-readiness.md) (stop 3), then go to [pr-ready](pr-ready.md).

**Stops:** each irreversible act.

**Reply:** the report in crq's `SKILL.md`.
