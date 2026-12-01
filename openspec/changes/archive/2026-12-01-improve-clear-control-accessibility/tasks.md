# Tasks

## 1. Minification tooling

- [x] 1.1 Add a `minify` recipe to `justfile` that rebuilds `clearable.min.js` and `clearable.min.css` from their sources with the `minify` CLI (design D4); verify `just minify` writes both files and `node --check` accepts the JS output

## 2. Accessible clear control

- [x] 2.1 Update `test_render` to expect the new control markup (design D1, D2); verify it fails on the current template
- [x] 2.2 Render the control as `<button type="button" class="clear-helper" aria-label="{% translate "Clear" %}" hidden>` with an `aria-hidden` `×` icon; verify `test_render` passes
- [x] 2.3 Switch `clearable.js` from the `hidden` class to the `hidden` attribute (design D2); verify by reading the diff that every `classList` use of `hidden` is gone
- [x] 2.4 In `clearable.css` remove the global `.hidden` rule and the IE hacks, add `.clear-helper[hidden] { display: none; }` and the button reset (design D2, D3); verify `grep` finds no `.hidden` selector outside `.clear-helper`
- [x] 2.5 Rebuild the minified assets with `just minify`; verify the `.min.*` files changed accordingly and `node --check` passes
- [x] 2.6 Add BREAKING CHANGES.rst entries for the new control markup, the removed `.hidden` rule and the class-to-attribute switch; verify the file renders without docutils warnings
- [x] 2.7 In the example project, check by hand: the control is hidden when empty, appears on typing and for a pre-filled field, Tab reaches it, Enter/Space clears the field and returns focus without submitting the form, and it looks as before

## 3. Integration

- [x] 3.1 Run `pytest` and `mypy`; verify both pass
- [x] 3.2 Run `openspec validate improve-clear-control-accessibility --strict`; verify it passes

## Workflow follow-up

- Archive the change after implementation and review.
