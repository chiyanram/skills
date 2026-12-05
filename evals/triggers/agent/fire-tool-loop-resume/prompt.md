---
description: A request with no slash that the agent skill must load for.
expected_outcome: The agent skill loads.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

The agent asks for approval before a risky tool call, but after the user approves it starts the whole turn again. Fix how the tool loop resumes.
