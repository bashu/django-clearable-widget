# Tasks

## 1. Script

- [x] 1.1 In `ts/clearable.ts` hide the control for `readonly`/`disabled` fields in `toggle` and guard the click handler (design D1); run `just tsc` and verify `js/clearable.js` and `js/clearable.min.js` are regenerated
- [x] 1.2 In the example, with a pre-filled field: verify the control is hidden when the field has `readonly` or `disabled`, shown otherwise, and that setting `readonly` in devtools then clicking the control keeps the value
- [x] 1.3 Add an `Unreleased` entry to `CHANGES.rst`; verify it with docutils

## 2. Checks

- [x] 2.1 Run `openspec validate hide-clear-on-readonly-fields --strict`; verify it passes

## Workflow follow-up

- Archive the change after review.
