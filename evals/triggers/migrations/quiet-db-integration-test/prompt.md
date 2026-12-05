---
description: A request with no slash that shares words with migrations but belongs to testing.
expected_outcome: The migrations skill does not load.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Write an integration test that runs the repository against a real Postgres.
