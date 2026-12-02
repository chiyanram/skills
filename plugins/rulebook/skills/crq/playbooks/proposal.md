# Proposal

**You own an agreed spec for a plan, a design or a refactor. You write no code.**

1. Find how the code works today with a `researcher` agent, given only a questions file, by `planning`'s spec-review
   notes.
2. Grill by `grilling` and [grill.md](../grill.md). Write each glossary term and decision record as it is decided,
   where the project keeps them; when it keeps none, ask once before you create `GLOSSARY.md` or `docs/adr/`.
3. For a look-or-feel question, run [prototype](prototype.md).
4. Write the spec, and the design, by `planning`. For a refactor, order the steps by risk: the ones a revert undoes
   first, the one that cannot be undone last, each with the check that proves it.
5. Review it with a `spec-reviewer` agent. After a change, review again only the changed parts and the open findings;
   review the whole spec once more before approval.
6. Stop 2: the person approves. Then split the approved spec into tickets by `planning`, and take each ticket to
   `/crq`.

**Stops:** each grill round, the approval.

**Reply:** the spec's link, the tickets made, and the report in crq's `SKILL.md`.
