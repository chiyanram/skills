---
description: A request with no slash that shares words with code-review but belongs to obs.
expected_outcome: The code-review skill does not load.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Review the log calls in this diff: levels and fields.
