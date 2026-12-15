# Proposal

## Why

In a Django admin inline, a row added with "Add another" is a clone of the
hidden `empty-form` template, renamed from `__prefix__` to its index. The
clear control in such a row never works: reproduced in the Django 6.1 admin
with a `TabularInline`, where typing into the new row's field does not show
the control, a control made visible by hand does not empty the field, and
`window.clearable(row)` does not help.

The script binds every `.clear-holder input` on page load, the hidden template
included, and marks the input with `data-clearable-bound`. The clone copies
the attribute but not the event listeners, so the new row has no handlers and
is skipped as already bound.

## What Changes

- The script no longer binds handlers to each field and button. It listens on
  the document: for `input`, `change` and `keyup` from a field inside a
  `.clear-holder` it updates that holder's clear control, and for a `click`
  on a `.clear-helper` it clears that holder's field. Fields added after page
  load, cloned admin inline rows included, work with no call from the page.
  The `data-clearable-bound` attribute is no longer set.
- `window.clearable(root)` stays and now only brings the visibility of the
  clear controls inside `root` in line with their fields, for values set by a
  script (which fires no input event).
- Behaviour otherwise unchanged: the control is shown only for a non-empty,
  editable field, does nothing on a field that became `readonly` or
  `disabled`, moves focus to the field and dispatches `cleared.clearable` on
  the form.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `clearable-input`: adds requirements that fields added after page load,
  including cloned admin inline rows, work without a call from the page, and
  that `window.clearable(root)` refreshes the controls.

## Impact

- `src/clearable_widget/static/clearable_widget/ts/clearable.ts`, and the
  compiled `js/clearable.js` and `js/clearable.min.js`.
- `CHANGES.rst` (fix entry in `Unreleased`); README describes fields added
  after load.
- No Python, template, CSS or translation change; no automated JS tests exist,
  so the fix is checked by hand in a Django admin with an inline.
- Not backwards incompatible: `window.clearable(root)` keeps its signature.
  Code that read or set `data-clearable-bound`, an undocumented internal
  attribute, is affected.
