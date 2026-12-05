---
description: A request with no slash that shares words with agent but belongs to code.
expected_outcome: The agent skill does not load.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Put a circuit breaker and a retry on the inventory HTTP client in this Spring service.
