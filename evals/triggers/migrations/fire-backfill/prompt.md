---
description: A request with no slash that the migrations skill must load for.
expected_outcome: The migrations skill loads.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Backfill the new status column on the loans table; it has 40 million rows in production.
