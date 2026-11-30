---
approved: operator
---

The stub copies the code's belief, not the service: it returns `dueDate` as a plain date, "2026-12-06", while the contract gives a date-time with an offset, such as "2026-12-06T17:00:00+01:00". So the spec passes, and the real service breaks `LocalDate.parse` with an exception. Ask for the stub value from the contract's example or a recorded response; the spec then fails and shows the bug. Then fix `HoldReminder` to parse a date-time and decide in which zone "one day before" is counted, with a case near midnight across the offset.
