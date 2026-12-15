# Proposal

## Why

The clear control is shown whenever the field has a value, so on a pre-filled
`readonly` field the user can press it and submit an empty value the field was
meant to keep. On a `disabled` field it is shown and works too, although the
field cannot be edited.

## What Changes

- The clear control is shown only while the field has a value and is neither
  `readonly` nor `disabled`.
- Activating the control does not empty a `readonly` or `disabled` field, even
  if the field became so after the page loaded.
- No change to the rendered markup, the widget class or its media.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `clearable-input`: "Clear control visibility" also depends on the field
  being editable, and the control never empties a non-editable field.

## Impact

- `static/clearable_widget/ts/clearable.ts`, and the generated `js/clearable.js`
  and `js/clearable.min.js`.
- `CHANGES.rst`: an entry in `Unreleased`.
