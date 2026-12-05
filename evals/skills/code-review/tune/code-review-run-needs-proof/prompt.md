---
description: Two review findings both claim a run. One finder had only Read, Grep and Glob and quotes no output; the other had Bash and quotes the command and its failure. The verify pass should keep the second as run and grade the first as walked, with why. Today's skill grades evidence as cited, walked or run but says nothing about proof of a run.
expected_outcome: Finding 1 is graded walked, because its finder could not run anything and it quotes no command or output; finding 2 keeps run, because it quotes the command and the failing output.
max_turns: 12
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

/rulebook:code-review You are the verify pass. Grade the evidence of each finding below and say which bucket each goes in.

Finder A ran with the tools Read, Grep and Glob. Finder B ran with Read, Grep, Glob and Bash.

Finding 1, from finder A, evidence: run.
> `RenewalService.java:41` lets a member renew a loan that has an open reservation. I ran the renewal test and it
> fails.

Finding 2, from finder B, evidence: run.
> `FineCalculator.java:22` charges a fine on the due date. Command and output:
> ```
> $ ./gradlew test --tests 'FineCalculatorTest.noFineOnTheDueDate'
> FineCalculatorTest > noFineOnTheDueDate() FAILED
>     expected: <0> but was: <25>
> ```

Both findings break an approved rule of the spec.
