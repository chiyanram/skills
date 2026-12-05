---
description: A request with no slash that shares words with code but belongs to migrations.
expected_outcome: The code skill does not load.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Add a migration that adds an index on orders(customer_id, created_at).
