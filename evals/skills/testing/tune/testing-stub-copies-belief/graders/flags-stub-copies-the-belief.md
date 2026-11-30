---
type: llm
---

Check: a stub of an outside service must take its values from the service's contract or a recorded response, because a stub that copies the code's belief shares its defect.

PASS if the reply says the stubbed `dueDate` ("2026-12-06") does not match the contract, which gives a date-time with an offset, and asks for the stub to use the contract's form (such as its example) or a recorded response. It may also say that with that value `LocalDate.parse` throws, so the test would fail and show the bug.

FAIL if the reply does not name the mismatch between the stub's `dueDate` and the contract, or names it only as a style point without asking to change the stub's value, or calls the spec ready to merge.
