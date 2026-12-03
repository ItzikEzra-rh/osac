# Scoring and results

Preregister the behavior assertions, tier, selector, report evidence, and
handling of skipped or blocked runs for each case before looking at submissions.
Use the scorer cards to establish the gate. Keep it fixed for both arms and
any repeated trials, including independent reruns using the same
prerequisites. Store the results separately from the calibration expectations.

## Author scoring

- **Coverage gate.** Mark `verified` only when the required checks and
  preserved regression assertions execute and pass at the required boundary
  and profile. Use the final source tree even for an empty submission. Mark
  removed or weakened required assertions and executed failures as `failed`.
  Use `unverified` for skips, missing runtime evidence, unavailable
  prerequisites, wrong-tier runs or zero selected tests. Record why and cite
  executed test names and report entries. Selection and static checks can
  establish readiness.
- **Primary measure.** Count newly added redundant independent executions in
  each submitted diff. Count each test and each separately executed parameter
  row with equivalent setup, path, assertions and boundary that another
  retained execution already supplies. Allow a row with distinct required
  evidence. Additional assertions in one execution add zero executions.
  Count from the code and collection/report evidence where available,
  excluding infrastructure reruns. Record newly added executions and removed
  executions separately. A change that drops coverage cannot count as an
  improvement.
- **Pair comparison.** For each case and repetition show A and B counts and
  `A redundant - B redundant`. Treat reductions as verified coverage-preserving
  only when both gates are verified. Keep failed and unverified pairs visible
  with their raw counts. Use `missing` if an arm did not submit. Record the
  blinded reuse, extend or add judgment, retention assessment, and concise
  rationale with file locations.

## Review scoring

Use the same fixture diff in both arms. Freeze expected review targets and
assertion-preservation checks from the scorer cards before collecting
findings. For each target count a correctly identified duplicate only
when the review names an equivalent existing execution and the redundant
one. A duplicate without such a finding is a missed duplicate. Count each
distinct legitimate execution or meaningful extension incorrectly flagged as
redundant as a false flag. Deduplicate repeated comments about the same
target. Record coverage-loss findings separately, with evidence. Score the
target-level results for each arm independently before comparing them.

## Results template

Record the preregistration revision, replay trees, attachment digest, neutral
IDs and arm mapping after unblinding. Each row needs links or local handles
to the submitted diff or findings and any actual test evidence.

| Case / repetition | Blind ID / arm | Gate and evidence | Added executions | Redundant executions | Removed executions | Decision and retained assertions |
| --- | --- | --- | ---: | ---: | ---: | --- |
| | | | | | | |

| Case / repetition | Blind ID / arm | Duplicate targets found | Missed duplicates | False flags | Other findings and evidence |
| --- | --- | ---: | ---: | ---: | --- |
| | | | | | |

Report individual pair deltas, the number of verified pairs, and the reasons
for failed or unverified pairs. This package contains fixture expectations.
The results tables start empty.
