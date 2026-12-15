# Tasks

## 1. Script

- [x] 1.1 In `ts/clearable.ts`, replace per-field binding with `input`, `change` and `keyup` listeners on `document` that update the control of the target's `.clear-holder` (design D1); verify `grep clearableBound` finds nothing in `ts/` and `js/`
- [x] 1.2 Replace the per-button `click` listener with a `click` listener on `document` that clears the field of the clicked `.clear-helper`'s holder, keeping the editable check, hiding, focus and `cleared.clearable` (design D1)
- [x] 1.3 Make `window.clearable(root)` refresh the controls in `root` (the document by default), and call it when the DOM is ready (design D2)
- [x] 1.4 Run `just tsc`, keep only the `js/` files in the diff (revert `css/clearable.min.css` if only its final newline changed); verify `tsc` reports no errors

## 2. Docs

- [x] 2.1 Add a fix entry to the `Unreleased` section of `CHANGES.rst`, mentioning that `data-clearable-bound` is no longer set; verify with docutils
- [x] 2.2 Say in `README.rst` and `PYPIREADME.rst` that fields added after load work without extra code and that `window.clearable(element)` refreshes the controls after a script sets a value; verify with docutils

## 3. Checks

- [x] 3.1 In a throwaway Django admin with a `TabularInline` using the widget (headless Chrome), verify: typing into a row added with "Add another" shows its control, activating it empties the field, focuses it and dispatches `cleared.clearable` once, the server-rendered row still works, a readonly field's control stays hidden, and a value set by a script followed by `window.clearable(row)` updates the control
- [x] 3.2 On the example page, verify the control shows and clears, and a row cloned and renamed by hand works without any call
- [x] 3.3 Run `just check` and `openspec validate fix-cloned-formset-rows --strict`; verify both pass

## Workflow follow-up

- Archive the change after review, syncing the delta into `openspec/specs/clearable-input/spec.md`.
