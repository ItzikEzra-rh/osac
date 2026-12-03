# Test-reuse calibration fixtures

These are three public-source starter cases for paired author and review
replays. They are known calibration examples and supply no hidden-holdout
evidence. The package records expectations and patch inputs. It contains no
measured runs.

For each case use the matching seed on the two pinned upstream snapshots in
the companion protocol. Keep this directory in the controller's workspace.
Give authors only the task text and seeded source. Give reviewers the same
task text, seeded source and candidate diff in each arm. Keep seed patches,
original public PR links and scorer cards outside the agent's workspace
and prompt.

| Case | Agent brief | Scorer card |
| --- | --- | --- |
| Formik selection | [Brief](formik.task.md) | [Assertions, gate and provenance](formik.scorer.md) |
| DiskImage filtering | [Brief](disk-image.task.md) | [Assertions, gate and provenance](disk-image.scorer.md) |
| VM resize | [Brief](vm-resize.task.md) | [Assertions, gate and provenance](vm-resize.scorer.md) |

The `*.patch.txt` files are inert text. Use the companion protocol's verifier
from a controller clone, with these files outside source snapshots. To apply
one by hand from a disposable replay checkout root, run
`git apply --check --index --unidiff-zero /absolute/path/to/case.seed.patch.txt`
then `git apply --index --unidiff-zero /absolute/path/to/case.seed.patch.txt`.
Apply a review patch only to a separate copy of a seeded tree for validation.
Review agents get the diff for inspection. A fresh seed is the base for every
session. The patches use zero context to keep repository whitespace hooks
from rewriting patch context.

When packaging, use `ItzikEzra-rh/osac:main` only. All fixture paths in
this branch are under this directory. Source patches are applied only in
replay snapshots, and deployed gates require a separately authorized run.
