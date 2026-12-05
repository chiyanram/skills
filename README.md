# skills

[![ci](https://github.com/chiyanram/skills/actions/workflows/ci.yml/badge.svg)](https://github.com/chiyanram/skills/actions/workflows/ci.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

One shared rulebook for coding agents: the agent that writes the code and the agent that reviews it read the same rules.

Two Claude Code plugins:

- [`rulebook`](plugins/rulebook/): skills the model loads by task. `code` and `testing` lean on Java, Spring, JPA,
  Spock and Angular; the others apply to any stack.
- [`toolbox`](plugins/toolbox/): tools a person types, such as `/toolbox:deslop`. Most are copied from other skill
  repos, with their licence notices.

Each skill is a short procedure for one job, with notes files beside it for what only some tasks need. Project values,
such as commands and paths, stay in the project's own `AGENTS.md`. Claude Code is the main harness and GitHub Copilot
CLI the second.

## Quick start

1. Install the plugins. On a machine with no GitHub SSH key, set `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` first.

   ```bash
   claude plugin marketplace add chiyanram/skills
   claude plugin install rulebook@chiyanram
   claude plugin install toolbox@chiyanram
   ```

   In GitHub Copilot CLI, run `copilot plugin marketplace add chiyanram/skills`, then `copilot plugin install` for
   each plugin. A Copilot CLI whose `copilot help skills` mentions `disable-model-invocation` refuses the model's
   call to a toolbox skill. An older one may load a toolbox skill without it being typed.
2. Paste this block into the file your agent reads for project instructions, so it loads the skills on a task that
   does not name them. In Claude Code, paste it into `CLAUDE.md`, or keep it in `AGENTS.md` and add the line
   `@AGENTS.md` to `CLAUDE.md`.

<!-- agents-index: built by `make index` from plugins/rulebook/hooks/index.txt; do not edit by hand -->
```text
Rulebook skills (rulebook plugin). Load the skill before you start, even when the task does not name it.
- `code`: before you write, change or review production code, a small fix or a refactor included.
- `testing`: before you write, change or review a test, and with each code change that needs a test.
- `playwright`: before you write, run or fix a browser end-to-end test, or its CI job.
- `agent`: before you write or review code that calls a language model or runs an agent.
Then read the notes file that the skill names for your task.
```
<!-- /agents-index -->

3. Type `/toolbox:onboard` in the project once. It proposes the lines an agent needs for that project, such as its
   verify command.

If the agent skips the skills, set `RULEBOOK_INDEX=1` in the `env` of `.claude/settings.json`: the plugin then prints
the same block at the start of each session. `RULEBOOK_REPORT_RULES=1` prints
[`hooks/report-rules.txt`](plugins/rulebook/hooks/report-rules.txt), the rules for replies a person reads.
A plugin changes only at a release, because each one sets a version and Claude Code updates on a new version. After a
release, run `claude plugin marketplace update chiyanram`, then `claude plugin update rulebook@chiyanram` and
`claude plugin update toolbox@chiyanram`.

## Docs

| read | when you want |
|---|---|
| [guide](docs/guide.md) | to take an idea or a ticket to a pull request, step by step |
| [reference](docs/reference.md) | what each playbook, stop, agent and review does, exactly |
| [explanation](docs/explanation.md) | why it works this way |
| [rulebook skills](plugins/rulebook/README.md#skills) · [toolbox tools](plugins/toolbox/README.md#tools) | the list of skills and tools |

A project points at a skill by name, never by path: "use the `testing` skill (rulebook plugin) and read its notes on
tests that call a model".

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) for people, [AGENTS.md](AGENTS.md) for coding agents.

## License

[MIT](LICENSE)
