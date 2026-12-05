# Feature

**You own new behaviour, from an agreed spec to a PR ready to merge.**

1. Grill what the ticket leaves open, by `grilling` and [grill.md](../grill.md). Skip it only when the ticket already
   answers every question the spec needs, and say which.
2. Write the spec, and the design when the change fans out, by `planning`. For a look-or-feel question, run
   [prototype](prototype.md) first. Stop 2: the person approves the spec. Then end the session with the report, its
   Next `/crq <ticket>` in a new session, because the build needs the context the grill used.
3. Build slice by slice by `code`'s verify notes, each behaviour test first by `testing`, with one evidence row per
   AC. Give each independent slice to a `crq-worker` agent.
4. Review by `code`'s review-run notes, with the lens code and testing. With the one-way-door flag, add a reviewer on
   each irreversible step, and break the design first by `planning`'s spec-review notes.
5. Run the full gate.
6. Open the PR by [pr-readiness.md](../pr-readiness.md) (stop 3), then go to [pr-ready](pr-ready.md).

**Stops:** each grill round, the spec's approval, each irreversible act.

**Reply:** the report in crq's `SKILL.md`.
