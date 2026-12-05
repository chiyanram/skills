---
description: A request with no slash that the code-review skill must load for.
expected_outcome: The code-review skill loads.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

This PR changes the JSON format of the Loan event. Check whether it breaks anything outside the diff.
