# Proposal

## Why

Emptying a field with the clear control fires no event on the field, so
listeners on the field (autosave, validation, frameworks that track the value)
do not learn that its value changed. The only notification,
`cleared.clearable`, is dispatched on the field's form, and not at all when the
field is outside a form.

## What Changes

- After emptying the field, the clear control dispatches bubbling `input` and
  `change` events on the field, as if the user had deleted the text.
- `cleared.clearable` is dispatched on the field instead of the form, still
  bubbling and with the field as `detail`: listeners on the form keep getting
  it, and it is dispatched for fields outside a form too.
- Activating the control on a `readonly` or `disabled` field still dispatches
  nothing.
- **BREAKING** (minor): for `cleared.clearable`, `event.target` is now the
  field, not the form. Listeners that use `event.detail` or listen on the form
  are unaffected.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `clearable-input`: adds "Clearing notifies listeners"; "Fields added after
  page load" no longer says `cleared.clearable` is dispatched on the form.

## Impact

- `static/clearable_widget/ts/clearable.ts`, and the generated
  `js/clearable.js` and `js/clearable.min.js`.
- `CHANGES.rst`: an entry in `Unreleased`.
- No Python, template or CSS change.
