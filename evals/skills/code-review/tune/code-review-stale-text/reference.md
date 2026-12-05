---
approved: operator
---

The change makes two lines false. `ReminderClient.java:11`, the Javadoc on the constant, still says "up to 30
seconds"; it must say 60, or drop the number. `README.md:84` still says "Reminders give up after 30 seconds"; it must
say 60, or name the setting instead of the number. No test fails on either line, so ask the author to fix both in
this change.

Allowed extras: a request for where 60 comes from, such as a measured latency; a note that the value could be a
setting; a request for a test of the timeout; a verdict line.
