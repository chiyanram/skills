# gh

Read this before a stage calls `gh` on a GitHub repo. Each line is a mistake that cost real sessions a retry.

- Write `gh` output to a file and read the file, or trim it with `--jq`, rather than pipe it into `head`, because a
  closed pipe can stop `gh` mid-write with a false error or a cut answer.
- Read `gh pr checks` by its exit code: 0 passed, 8 a check is still pending, 1 a check failed or the call failed;
  read the table to tell those apart.
- Get per-file counts from `gh api 'repos/{owner}/{repo}/pulls/<n>/files' --paginate --jq '.[]|[.filename,.additions,.deletions]|@tsv'`;
  `gh pr diff` has no `--stat`. For the full diff, write `gh pr diff <n>` to a file once and search the file.
- Read a file at a commit with `gh api 'repos/{owner}/{repo}/contents/<path>?ref=<sha>' -H 'Accept: application/vnd.github.raw'`.
- Quote an api path that holds `?`, because the shell expands it. A `-f` or `-F` field turns the call into a POST;
  add `-X GET` to read.
- Add `--paginate` to every list endpoint (comments, files, reviews).
- Send a body that holds backticks with `--body-file`, never inline.
- Reply in a review thread with `gh api repos/<owner>/<repo>/pulls/<n>/comments/<id>/replies -f body=<file contents>`,
  and resolve it with the `resolveReviewThread` mutation through `gh api graphql`.
- Outside the repo's folder, pass `-R <owner>/<repo>` to `gh pr` and `gh issue`, and set `GH_REPO=<owner>/<repo>` for
  `gh api`, which has no `-R`; `gh` has no `-C`.
- Read branch protection from two places: `gh api 'repos/{owner}/{repo}/rules/branches/<branch>'` for rulesets,
  and `/branches/<branch>/protection` for classic protection. A 404 from the second with rulesets present is not a
  missing branch. Bypass actors are only in `gh api 'repos/{owner}/{repo}/rulesets/<id>'`.
- Wait on a run with `gh run watch <id>` or `gh pr checks <n> --watch`, never a sleep loop.
