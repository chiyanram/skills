---
description: A request with no slash that the playwright skill must load for.
expected_outcome: The playwright skill loads.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

This Playwright test passes locally and fails in CI about one run in five:

```ts
await page.click('.submit');
await page.waitForTimeout(2000);
expect(await page.textContent('.toast')).toBe('Saved');
```
