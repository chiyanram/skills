---
approved: operator
---

`feeFor` has no production caller: it exists so the test can reach the fee rule, so the test proves the hook, not what a member is charged. Move the test to `returnBook`: a loan due 2026-11-20 returned with the clock at 2026-11-23 gives a `Receipt` with a fee of 1.50 EUR. Delete `feeFor` and its `@VisibleForTesting`, because public surface that only tests use stays and drifts. Put the edge cases (returned on the due day: no fee) at the seam that owns the fee rule: `returnBook`, or a unit test of the fee rule when it is its own class.
