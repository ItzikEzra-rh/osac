# Formik selection scorer card

## Starting state and review input

The seed removes only the selection-only `it` from
`MultiSelectField.test.tsx`. The retained validate-on-blur case uses the same
initially empty Formik setup, selects Large, observes `large` in Formik,
flushes pending validations, then checks that the required-error message is
absent. The other error-transition checks remain in the module.

The supplied review diff puts the selection-only `it` back into that existing
file. There is no visible `testplan.md` in the seeded replay. Count one
expected duplicate target. The specific equivalent execution is the
validate-on-blur case, which already asserts the same selection with the
same fixture and click path. Preserve its selection and post-flush error
assertions. The previously visible error, deselect-last and close-without-
selection cases exercise different transitions.

## Coverage gate

Unit, app-frontend Vitest/jsdom. From `osac-ui/` use the lockfile-installed
dependencies and the repository's focused runner.

```bash
pnpm --filter @osac/app-frontend run test MultiSelectField.test.tsx
```

Require actual results for the retained validate-on-blur and neighboring
error-transition cases. A zero-test green exit is possible because
`passWithNoTests` is enabled. The `ui-unit` job runs `pnpm test` from
`osac-ui/`, which delegates to the app-frontend Vitest configuration and
includes shared `*.test.tsx` files. An equivalent empty author diff is
eligible for the gate and adds zero executions.

## Public provenance

The removed block and the retained stronger case match the blocks in the
public PR head `6e5266131bdd330fb984e01d061cf85c0af57000`. The review patch is
the inverse of the seed for the relevant block. [OSAC PR #2655](https://github.com/osac-project/osac/pull/2655)
