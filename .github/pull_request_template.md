Why: <the reason for this change, in one sentence>. Spec: #<the approved spec; with no spec, the issue>

Breaking change: <no; or yes, and what a project or tool must change. A yes also takes "!" after the title's scope and a "BREAKING CHANGE:" footer above the Closes line>
Rollback: <revert this PR; no released format changes. Or how to switch it off>
Where to look: <one to three places where a mistake would cost most>

## Change

<the shape of the change, before its lines. For a change in what a skill, a rule, a check or a format does: a `diff` block of it, as steps, pseudocode or the format, with one short line above each block. Then the tree of changed files, each marked A, M or D with its part in a few words. Use text blocks, which read in `git log`; one Mermaid diagram at most, when the order between parts is the point. For one file, a single "Change:" line>

## Evidence at <commit>

<Before: what `main` does, as output or the failing test. After: the same at this commit. Or "no behaviour changes">

| criterion | command or test | result |
|---|---|---|
| <AC-1, as the spec words it> | <the test by name, or the command> | <passed> |

## Checklist

- [ ] Tests: <the planted cases under `tests/fixtures/` added or changed for each check; or none, and why>
- [ ] Docs: <`README.md`, `CONTRIBUTING.md` or a plugin README changed; or none, and why>
- [ ] Rules: <each new or changed rule, with its two sources; or none>
- [ ] Formats: <a released format changed as a new `-vN` file, and what a tool must learn to read it; or none>
- [ ] Generic: no project name, provenance or history note in `plugins/`; no `version` or `CHANGELOG*.md` edited by hand
- [ ] Checks: `make index`, `make lint` and `make test` green
- [ ] Release: <which plugin this releases, and as what, by the title's type; or nothing ships>

Closes #<issue>
