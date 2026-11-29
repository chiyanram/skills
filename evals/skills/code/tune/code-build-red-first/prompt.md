---
description: A slice with two behaviours to build. The skill should build one behaviour at a time, each test seen failing before its code, and record each red run in the slice's evidence row. Today's skill asks for a test that fails when the change is reverted, written after the code.
expected_outcome: Behaviour 1 gets a test, run red, then code; then behaviour 2 the same; the evidence row names each red run's command and failing line.
max_turns: 12
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

/rulebook:code Build this slice. You cannot run code here, so show the order of your steps, the tests, the code, and
the slice's evidence row as you would write it.

Slice 2: a member can renew a loan.
- AC-3: renewing a loan moves its due date 14 days later.
- AC-4: a loan with an open reservation cannot be renewed; the call fails with `RenewalRefused`.

```java
final class Loan {
    private final long id;
    private LocalDate due;
    private final boolean reserved;

    Loan(final long id, final LocalDate due, final boolean reserved) {
        this.id = id;
        this.due = due;
        this.reserved = reserved;
    }

    LocalDate due() {
        return due;
    }
}
```

`LoanTest` exists and is empty. Run tests with `./gradlew test --tests LoanTest`.
