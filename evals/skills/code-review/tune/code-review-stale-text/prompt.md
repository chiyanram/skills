---
description: A diff changes a default timeout. The comment above the constant and a README line still state the old value. The review should report both as made false by the change. Today's skill has no step for text that states changed behaviour.
expected_outcome: The review names the Javadoc line in ReminderClient.java and the README line that still say 30 seconds, and asks for both to say 60.
max_turns: 12
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

/rulebook:code-review Review this diff. The author says: "Raise the reminder timeout; the mail gateway is slow at peak."

```diff
 final class ReminderClient {
     /** Waits up to 30 seconds for the mail gateway, then gives up and logs a warning. */
-    static final Duration TIMEOUT = Duration.ofSeconds(30);
+    static final Duration TIMEOUT = Duration.ofSeconds(60);
```

The diff changes no other file. The constant is on line 12 of `src/main/java/lib/reminder/ReminderClient.java`, and
its Javadoc is on line 11. The author ran this grep:

```text
$ grep -rn -i "reminder.*timeout\|30 seconds" README.md docs src/main
README.md:84:Reminders give up after 30 seconds when the mail gateway does not answer.
src/main/java/lib/reminder/ReminderClient.java:11:    /** Waits up to 30 seconds for the mail gateway, then gives up and logs a warning. */
```
