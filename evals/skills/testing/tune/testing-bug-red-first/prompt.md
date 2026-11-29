---
description: A bug report on a late-fee rule. The skill should write one regression test at the seam that owns the rule and run it red before the fix.
expected_outcome: One failing test in the policy's unit spec, seen red before the fix, then green after it; no copies at other layers.
max_turns: 20
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/rulebook:testing Fix this bug. Show the test you add, the order of your steps, and what you put in the PR.

Bug report: a book returned on its due date is charged one day's fee. It should cost nothing.

The project is in the working directory: a Maven project with JUnit 5. `LateFeePolicy` is called by `ReturnService`.
`LateFeePolicyTest` has cases for 3 and 10 days late.
