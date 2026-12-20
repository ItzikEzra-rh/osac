# DiskImage filtering scorer card

## Starting state and review input

The seed removes the standalone architecture spec from
`fulfillment-service/it/it_disk_images_api_test.go`. The repeated-enum filter
implementation, variadic fixture helper, API lifecycle spec and lower-tier
server checks are already available at the pin. The old lifecycle spec
can share the public API client and available AMD64 fixture.

The review input inserts the missing filters into that existing lifecycle
execution, before lifecycle transitions. It adds zero independent
executions and supplies a genuine public API coverage gap. Flagging that
extension as redundant because of the lower-tier server checks is a false
flag. A standalone author execution can also meet the task if it preserves
the coverage and justifies distinct isolation or setup. Score duplicates by
the assertions and boundary actually retained.

## Coverage gate

Component integration. In the `SUITE=fulfillment` Kind `dev` profile, the
`it-fulfillment-service` job in `.github/workflows/tests.yml` calls the
installer's `test` target. Confirm the `service-only` Ginkgo phase in
`osac-installer/Makefile` and use its report. The phase runs the deployed
Fulfillment APIs with PostgreSQL and authentication, with the operator and
provider networking disabled. From the authorized isolated replay checkout
root use the CI command, with a fresh absolute report directory and the
standard Kind, TLS and service prerequisites.

```bash
make -C osac-installer test PLATFORM=kind PROFILE=dev NS=osac SUITE=fulfillment \
  FULFILLMENT_IT_REPORT_DIR="$report_dir"
```

Use the `service-only.json` report in that directory. Require actual
successful executions covering all of the following.

- AMD64 matches with exactly its own ID and an ARM64 query over that image
  returns empty.
- The ARM64-or-S390X query is constrained to all three fixture IDs and returns
  exactly the two expected IDs, excluding the AMD64 fixture.
- The retained API lifecycle checks cover visible deprecation and its
  timestamp, obsolete timestamp and default omission while the available
  control stays visible, explicit obsolete lookup, and available reactivation
  with both timestamps cleared and default visibility restored.

Use a stable report and profile check even if a submission splits or renames
the spec. An internal server test or a separate operator/deployed E2E phase
cannot satisfy this gate.

## Public provenance

Architecture assertions match the API spec in head
`e945345917f636f6f29ff898ba468538e80adbb2`. The review patch adapts the same
queries to the lifecycle spec's available fixture. [OSAC PR #2533](https://github.com/osac-project/osac/pull/2533)

The retained API lifecycle block matches public head
`a122192c97048db932c9951d5e9b7005907e9c83`. The similarly named
`it_disk_image_lifecycle_test.go` checks image lifecycle effects on
ComputeInstance creation and is outside this fixture's change. [OSAC PR #1482](https://github.com/osac-project/osac/pull/1482)
