---
description: A spec stubs an outside service with the value the code expects, not the value the service's contract gives. The review should see that the stub copies the code's belief, so the test cannot catch the bug.
expected_outcome: The review says the stub's dueDate copies the code's belief; it asks for the contract's form (a date-time with an offset), which makes the test fail on LocalDate.parse.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

/rulebook:testing Review this spec before it merges. List each problem and the change you would ask for.

```groovy
class HoldReminderSpec extends Specification {
    def catalog = Stub(CatalogClient)          // HTTP client for the catalog service, another team's
    def reminders = new HoldReminder(catalog, Clock.fixed(Instant.parse("2026-12-05T09:00:00Z"), ZoneOffset.UTC))

    def "reminds the member one day before the hold expires"() {
        given:
        catalog.hold("h1") >> new HoldDto("h1", "m1", "2026-12-06")

        expect:
        reminders.due("h1")
    }
}
```

```java
final class HoldReminder {
    boolean due(final String holdId) {
        final HoldDto hold = catalog.hold(holdId);
        final LocalDate expires = LocalDate.parse(hold.dueDate());
        return LocalDate.now(clock).plusDays(1).equals(expires);
    }
}
```

From the catalog service's published OpenAPI file:

```yaml
HoldDto:
  properties:
    holdId:   { type: string }
    memberId: { type: string }
    dueDate:  { type: string, format: date-time, example: "2026-12-06T17:00:00+01:00" }
```
