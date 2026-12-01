# Proposal

## Why

The widget's script is small and self-contained, which makes it a good, low-risk
place to learn TypeScript. Writing it in TypeScript also lets the compiler catch
mistakes the plain script hides today, such as `querySelector` returning `null`
or `parentNode` not being an element.

## What Changes

- Move the script source to
  `src/clearable_widget/static/clearable_widget/ts/clearable.ts`, written in
  strict TypeScript, next to the compiled output, and exclude the `ts/`
  directory from the wheel and sdist so it is never shipped.
- Add a `tsconfig.json` that compiles it to
  `src/clearable_widget/static/clearable_widget/js/clearable.js` as a classic
  browser script (no modules), as today.
- Add a `just` recipe that compiles with `tsc` and then minifies.
- The compiled `clearable.js` and `clearable.min.js` stay committed; the
  package, its markup, its JavaScript behaviour and its public API
  (`window.clearable`, the `cleared.clearable` event) do not change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. This is a tooling and source-language change with no change to the
widget's observable behaviour, so the change sets `skip_specs: true`.

## Impact

- New files: `static/clearable_widget/ts/clearable.ts`, `tsconfig.json`.
- Changed: `justfile`; `pyproject.toml` (build exclusion for `ts/`); `clearable.js` and `clearable.min.js` become build
  outputs (regenerated, behaviour unchanged).
- Tooling: `tsc` (TypeScript 6, installed via MacPorts here) is needed only to
  rebuild the script, not to install, use or test the package. No npm,
  `package.json` or `node_modules`.
- CI and Python tests are unaffected; the built wheel and sdist contain the
  same files as before.
