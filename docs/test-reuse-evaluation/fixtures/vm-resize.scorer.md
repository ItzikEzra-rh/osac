# VM resize scorer card

## Starting state and review input

The seed removes the obsolete-current regression test and its case-only
imports. It also removes the one resize README row pointing to the missing
test. The older active-current no-op in the sanity module is still present.
The review diff restores the historical regression test and its imports.

The new case uses a running instance on an active type, changes that same type
through deprecated to obsolete, and edits to the unchanged type through the
CLI. The older case submits the same type while it is still active. The
assertion shapes overlap, but the submitted regression reaches a distinct
live obsolete-current path. Flagging this execution as redundant is a false
flag. Reuse of setup/helpers is welcome if each state gets independent live
evidence and the selectors retain both executions.

## Coverage gate

E2E, the deployed `vmaas-ci` profile with Fulfillment, operator, AAP, KubeVirt,
storage and VMaaS tenant networking, using the pinned checkout's test runner,
VM templates and configured CLI/API/hub/VM access. The pinned
`.github/workflows/e2e-vmaas-full-install.yml` selects the `vmaas` service
root and permits the `regression` marker in its full tier. The default
sanity-only run excludes the regression test. The reusable
`osac-project/osac-test-infra` full-install workflow uses `PROFILE=vmaas-ci`
on OpenShift. Record the backend revision for both arms.

From the prepared checkout root, an authorized runner can focus the full
tier's two required targets as follows. Set `report_file` to a fresh JUnit
path. Preregister both target behaviors even if implementation uses other
names or a table.

```bash
uv run pytest -n 0 -m 'sanity or regression' --junitxml="$report_file" \
  tests/e2e/vmaas/sanity/test_compute_instance_instance_type.py::test_compute_instance_resize_to_current_type_is_noop \
  tests/e2e/vmaas/regression/resize/test_compute_instance_resize.py::test_resize_to_current_obsolete_type_is_noop_via_cli
```

Require both behaviors to execute successfully. The obsolete-current check
must establish the obsolete state and successful real CLI edit, then check
the public API still names the same type, the hub CR's generation, desired
configuration version and job IDs stay unchanged, and
`ConfigurationApplied` is true. Retain the older active-current no-op
with the warning, public type and CR checks. Collection alone cannot
verify either path.

## Public provenance

Public head `a151573007b3695bdda55a53ad310e866b3424ee` supplies the obsolete
case and README row. The active-current case in the replay matches the same
case in that head's parent `6557274cd43f1cad95324f56790e6558c4bdb69f`. [OSAC PR #2680](https://github.com/osac-project/osac/pull/2680)
