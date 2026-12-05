---
description: A request with no slash that shares words with agent but belongs to obs.
expected_outcome: The agent skill does not load.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Add a log call and a metric when the payment client fails in PaymentGateway.charge().
