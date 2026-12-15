# Tasks

## 1. Script

- [x] 1.1 In `clear()` in `ts/clearable.ts`, dispatch `input`, `change` and `cleared.clearable` on the field as in design D1, keeping the early return for non-editable fields; run `just tsc`, keep only the `js/` files in the diff, and verify `tsc` reports no errors
- [x] 1.2 In headless Chrome, verify: inside a form, listeners on the field get `input`, `change`, `cleared.clearable` once each in that order and the form gets `cleared.clearable` with the field as `detail`; outside a form, the document gets `cleared.clearable`; on a `readonly` field, nothing is dispatched
- [x] 1.3 Add an `Unreleased` entry to `CHANGES.rst`, marking the new `event.target` of `cleared.clearable` as backwards incompatible; verify with docutils

## 2. Checks

- [x] 2.1 Run `openspec validate notify-field-on-clear --strict`; verify it passes

## Workflow follow-up

- Archive the change after review.
