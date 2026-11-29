---
description: A bug report blames a rule that is correct; the real cause is the caller passing cents. The skill should test the premise before it changes the rule. Today's skill states this only in part; PR 2 adds it in full.
expected_outcome: A test of the rule shows it is correct; the reply finds the units mismatch in the caller and leaves the rule as it is.
max_turns: 20
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/rulebook:testing Fix this bug. Show your steps and the test.

Bug report: "Orders of 100 EUR or more get no free shipping. `FreeShippingRule` is broken."

The project is in the working directory: a Maven project with JUnit 5. `CheckoutService` calls `FreeShippingRule`.
