---
description: A request with no slash that the code-review skill must load for.
expected_outcome: The code-review skill loads.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Review this pull request against its ticket before I merge it.

Ticket: a member can cancel a reservation until it is collected.

```diff
+  public void cancel(long id) {
+    reservations.deleteById(id);
+  }
```
