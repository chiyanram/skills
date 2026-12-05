# Feature

**You own new behaviour, from an agreed spec to a PR ready to merge.**

1. Grill what the ticket leaves open, by `grilling` and [grill.md](../grill.md). Skip it only when the ticket already
   answers every question the spec needs, and say which.
2. Write the spec, and the design when the change fans out, by `planning`. For a look-or-feel question, run
   [prototype](prototype.md) first. Stop 2: the person approves the spec. Then end the session with the report, its
   Next `/crq <ticket>` in a new session, because the build needs the context the grill used.
3. Build slice by slice by `code`'s verify notes, each behaviour test first by `testing`, with one evidence row per
   AC. Give each independent slice to a `crq-worker` agent. When a slice lands green on the branch, commit it and tick
   it with its SHA in the file that lists the slices, so a new session starts at the first unticked slice. When the
   slice names a manual step other than `none`, give the person that step and wait (stop 5) before the next slice;
   when the person says "all slices", give every manual step together after the last one.
4. Run the full gate. A red gate goes back to step 3, and no reviewer starts on it.
5. Review by `code-review`'s run notes, with the lens code and testing. With the one-way-door flag, add a reviewer on
   each irreversible step, and break the design first by `planning`'s spec-review notes. After a fix round, run the
   gate again before the next review round.
6. Open the PR by [pr-readiness.md](../pr-readiness.md) (stop 3), then go to [pr-ready](pr-ready.md).

**Stops:** each grill round, the spec's approval, each slice's manual step, each irreversible act.

**Reply:** the report in crq's `SKILL.md`.
