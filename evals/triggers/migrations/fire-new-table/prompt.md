---
description: A request with no slash that the migrations skill must load for.
expected_outcome: The migrations skill loads.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Write a database migration for a new reservations table with a foreign key to books.
