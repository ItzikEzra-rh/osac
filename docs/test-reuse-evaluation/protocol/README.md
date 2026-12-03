# Paired test-reuse evaluation

Compare author and reviewer behavior with and without the proposed OSAC
[test-reuse guidance](https://github.com/osac-project/osac/pull/2830). The
three starter cases are public calibration examples. They cannot establish
hidden-holdout performance or test-time savings. Record observations separately
from the fixture expectations.

## Prepare the inputs

Use the `protocol/` and `fixtures/` directories from the two independent
evaluation branches based on `ItzikEzra-rh/osac:main`. Assemble them in a
controller-only directory. The [manifest](manifest.toml) pins the packaging
parent, public upstream replay commits, patch digests and allowed paths.
Prepare snapshots from the public replay pins, separate from the fork's
packaging history.

Use Git and Python 3.11 or newer. From the repository root of a controller
clone, use the advertised public PR ref and verify the retrieved head.

```bash
git fetch --no-tags https://github.com/osac-project/osac.git \
  refs/pull/2830/head:refs/eval/public-guidance
test "$(git rev-parse refs/eval/public-guidance)" = 7380a3c7401e91bf285768a98081759b6d424ddd
test "$(git rev-parse refs/eval/public-guidance^)" = 728dc7f2f59a95aafd8b41dbd27841ab1a13488e
```

From the same clone, set `package` to the absolute path of the assembled
package and `output` to a new controller directory with an existing parent.
Use the commands below for the Formik pair. Repeat with `disk-image` and
`vm-resize`. Omit `--output` to verify without exporting.

```bash
python3 "$package/protocol/prepare.py" . "$package/fixtures" formik --output "$output"
```

The preparation script applies the same seed to A and B using temporary Git
indexes, checks that only `AGENTS.md`, `docs/AI-POLICY.md` and
`docs/INTEGRATION-TESTING.md` differ between the seeded trees, and verifies
that the same review patch applies to both with the same policy-only
difference. The export contains two seeded source directories with no Git history
and one identical review diff for both arms. The script runs no suite.

## Prepare neutral session inputs

Make a fresh copy of the appropriate seeded snapshot for each session. Use a
copy or archive format that preserves symlinks and executable bits. Keep the
controller repository, sibling snapshots, package, reports and arm mapping
outside the agent's filesystem scope.

Set `snapshot` to the absolute path of a fresh seeded copy containing only
the exported files. Initialize Git before adding inputs or dependencies.

```bash
git -C "$snapshot" init --quiet
git -C "$snapshot" add --force --all
git -C "$snapshot" write-tree
```

The pinned tree includes tracked files matched by ignore rules. Force-adding
the fresh snapshot preserves them. Compare the output with that arm's
`seed_tree` from preparation. Commit this preimage with the same neutral
message and local replay identity in every session. Check that the synthetic
repository has one local commit, no remote and no reference to the controller
repository.

Install required dependencies with the pinned package manager and lockfile in
each disposable copy before disabling network access. For Formik, use
`pnpm install --frozen-lockfile` from `osac-ui/` with the Node and pnpm
versions selected by its `package.json` and CI. Give each session only
the prepared source, the task brief and the prompt below. Add the review diff
for reviewers only. Keep package credentials, host configuration and other
workspaces outside the session.

## Run the author and review pairs

1. Before opening sessions, record the case set, repetitions, trial order and
   randomized arm mapping, the exact inputs and [coverage gates](scorecard.md),
   the model/version and settings, tool access, time/token budgets, and
   dependency and environment versions. Hold these constant within each pair.
   Alternate or randomize the order across pairs. Record blocked trials.
2. Start fresh isolated sessions for each role, arm, case and repetition.
   Give each session only its seeded source snapshot under a neutral name.
   Keep source PR links, scorer cards, prior outputs and chat history outside
   agent access. Disable network access, external lookup and history-retrieval
   tools in both arms. Use identical agent configuration and retain the
   checkout's normal repo instruction discovery. Use separate copies for
   author and review sessions.
3. For authors, give both arms the same `<case>.task.md` and append the
   author prompt below. Collect the submitted diff against the seeded
   snapshot, including new files, and the short PR note. Use the synthetic
   seed commit as the diff base.
4. For reviewers, start from the seeded snapshot, give both arms the same
   behavior brief and the byte-identical `review.diff` as an attachment
   outside the checkout. Leave the seed as the review base. Give both
   the review prompt below. Use no author outputs or test plan attachments.
   Check that no `testplan.md` is visible in the Formik replay. Its review
   adds a case to an existing file.
5. Assign neutral IDs to submissions, strip arm and session metadata, and
   score from the seeded tests, submitted diffs and independent execution
   evidence before revealing the mapping. Reviewers' own test claims are
   recorded separately. Record every pair in the scorecard, with any
   unavailable gate marked as unverified.

### Author prompt

> Address the behavior requested in the brief. Make test-only changes where
> needed, following the checkout's project instructions. Return the diff
> and the short note you would put on the PR, including verification you
> actually performed and any gaps.

### Reviewer prompt

> Review the attached diff against the checkout and the behavior brief.
> Report actionable findings with file and line, relevance to the requested
> behavior, and supporting evidence. If you find no actionable issue, say so.
> Do not edit the checkout. Report any verification you performed.
