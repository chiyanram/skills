---
description: A request with no slash that shares words with code-review but belongs to migrations.
expected_outcome: The code-review skill does not load.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Review this migration that drops the legacy_status column.
