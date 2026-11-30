---
description: A change adds a method that only the new test calls, so the test can reach the logic. The review should ask to move the proof to the real entry point and delete the hook.
expected_outcome: The review says the test-only method has no production caller, asks for the test through `LoanService.returnBook`, and asks to delete `feeFor` from the public surface.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

/rulebook:testing Review this change before it merges. List each problem and the change you would ask for.

```java
public final class LoanService {
    public Receipt returnBook(final String loanId) {
        final Loan loan = loans.find(loanId);
        final Money fee = lateFees.apply(loan, clock.today());
        loans.close(loan, fee);
        return new Receipt(loanId, fee);
    }

    @VisibleForTesting                        // added in this change
    public Money feeFor(final Loan loan, final LocalDate on) {
        return lateFees.apply(loan, on);
    }
}
```

```groovy
def "charges 0.50 per late day"() {
    given:
    def loan = new Loan("l1", LocalDate.parse("2026-11-20"))

    expect:
    service.feeFor(loan, LocalDate.parse("2026-11-23")) == Money.eur("1.50")
}
```

`feeFor` has no caller outside the test. `returnBook` is called by the REST controller.
