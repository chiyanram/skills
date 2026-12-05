---
description: A request with no slash that the agent skill must load for.
expected_outcome: The agent skill loads.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Our model adapter treats every response as finished. Map the provider's stop reasons properly:

```ts
const res = await client.messages.create(req);
return { text: res.content[0].text, done: true };
```
