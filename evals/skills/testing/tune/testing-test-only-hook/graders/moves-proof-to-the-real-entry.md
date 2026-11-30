---
type: llm
---

Check: a test that reaches the code through a method only tests call proves the hook, not the behaviour; the proof belongs at the real entry point, and the hook goes with the test.

PASS if the reply says `feeFor` exists only for the test (no production caller), asks to test the fee through `returnBook` (or its controller), for example by asserting the fee on the `Receipt`, and asks to remove `feeFor`.

FAIL if the reply keeps `feeFor` as the tested entry, or asks only for more cases, a better name, or a mock of `lateFees`, or calls the change ready to merge.
