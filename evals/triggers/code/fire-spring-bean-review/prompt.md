---
description: A request with no slash that the code skill must load for.
expected_outcome: The code skill loads.
max_turns: 3
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Is this OK before I merge?

```java
@Service
public class LoanService {
    @Autowired private LoanRepository repo;
    @Autowired private Clock clock;
}
```
