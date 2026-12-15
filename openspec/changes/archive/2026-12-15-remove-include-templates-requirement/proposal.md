# Proposal

## Why

The requirement "Standalone include templates" only restates the contents of
`clearable_widget/clearable_widget_css.html` and
`clearable_widget/clearable_widget_js.html`, and since
`serve-readable-assets-in-debug` it is also wrong: it says they link the files
the widget declares, but with `DEBUG` on they keep the minified ones.
django-charsleft-widget has no such requirement.

## What Changes

- Remove the requirement "Standalone include templates".
- No change to the templates, the widget or the README.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `clearable-input`: "Standalone include templates" is removed.

## Impact

- `openspec/specs/clearable-input/spec.md` (on archive).
