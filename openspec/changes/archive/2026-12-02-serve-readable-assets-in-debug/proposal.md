# Proposal

## Why

The widget's form media always loads `clearable.min.js` and
`clearable.min.css`, so in development the browser's tools show one minified
line of each. Django's own admin loads the readable script when `DEBUG` is
true and the minified one otherwise, and django-charsleft-widget now does the
same; this package already ships both versions of both files.

## What Changes

- The widget's form media references `clearable_widget/js/clearable.js` and
  `clearable_widget/css/clearable.css` when Django's `DEBUG` setting is true,
  and the `.min` files otherwise; the JS and the CSS switch together. `DEBUG`
  is read each time the media is built, not at import.
- The bundled include templates (`clearable_widget_js.html`,
  `clearable_widget_css.html`) stay unchanged and keep loading the minified
  files: a template cannot reliably tell whether `DEBUG` is on, and
  `{{ form.media }}` is the documented way to load the assets.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `clearable-input`: "Declared static assets" picks the JS and CSS files by
  `DEBUG`.

## Impact

- `src/clearable_widget/widgets.py`: `MediaMixin` builds the media in a
  `media` property instead of a static `Media` class.
- `tests/test_widgets.py`: media tests for both `DEBUG` values.
- `CHANGES.rst`: an entry in a new `Unreleased` section (3.0.0 is out).
- Not backwards incompatible: with `DEBUG = False` the media is the same as
  before. `MediaMixin.Media` no longer exists; `MediaMixin` is not exported
  from the package and not documented.
