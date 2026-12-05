---
description: A request with no slash that the testing skill must load for.
expected_outcome: The testing skill loads.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Write a unit test for OrderService.place(): it must reject an order with no lines.
