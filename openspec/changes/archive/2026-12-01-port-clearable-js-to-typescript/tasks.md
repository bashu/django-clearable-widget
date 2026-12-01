# Tasks

## 1. TypeScript setup

- [x] 1.1 Replace the `tsc --init` `tsconfig.json` with the one from design D3; verify `tsc -p . --showConfig` prints the expected options
- [x] 1.2 Add the `build.exclude` entry for `ts/` to `pyproject.toml` (design D1)

## 2. Port the script

- [x] 2.1 Write `static/clearable_widget/ts/clearable.ts` with the `Window` declaration (design D2) and the typed functions (design D4), plus a header comment saying `clearable.js` is generated from it; verify `tsc -p . --noEmit` reports no errors
- [x] 2.2 Show that strict checking works: temporarily remove the `parentNode` null check and verify `tsc` reports an error, then restore it
- [x] 2.3 Add a `just tsc` recipe that runs `tsc -p .` and then `just minify` (design D5); verify it regenerates `clearable.js` and `clearable.min.js` and `node --check` accepts both
- [x] 2.4 Review the diff of the generated `clearable.js` against the previous hand-written version; verify the logic is unchanged (same selectors, events, `hidden` handling, `cleared.clearable` dispatch, `window.clearable`)
- [x] 2.5 In the example project, check by hand that the clear control still works (hidden when empty, appears on typing and for a pre-filled field, clears and refocuses on click and keyboard)

## 3. Integration

- [x] 3.1 Run `pytest`, and verify that `uv build` artifacts (wheel and sdist) do not contain `ts/` or `tsconfig.json`
- [x] 3.2 Run `openspec validate port-clearable-js-to-typescript --strict`; verify it passes

## Workflow follow-up

- Archive the change after implementation and review.
