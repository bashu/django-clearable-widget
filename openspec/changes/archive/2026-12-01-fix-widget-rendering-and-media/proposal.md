# Proposal

## Why

`ClearableInput` declares its static assets by calling `staticfiles_storage.url()`
in the `Media` class body, which runs when the package is imported, i.e. during
`django.setup()`. With `ManifestStaticFilesStorage` and `DEBUG = False`, before
`collectstatic` has produced a manifest, this raises
`ValueError: Missing staticfiles manifest entry` and every `manage.py` command
fails, including the `collectstatic` run that would create the manifest. The
widget also renders its wrapper with `render_to_string()`, bypassing the form
renderer, so `FORM_RENDERER` and the renderer passed by the form are ignored.

## What Changes

- Declare `Media` assets as relative static paths, so URLs are resolved through
  `static()` when the media is rendered, not at import time. Importing the
  package no longer touches static files storage.
- Render the widget through Django's form widget template machinery
  (`template_name` + `get_context()`), so the wrapper template is rendered by
  the form renderer in use.
- **BREAKING** (template overrides only): the context of
  `clearable_widget/input.html` changes from the pre-rendered `widget` string
  and `name` to Django's standard widget context (`widget` dict). Projects that
  override this template must update it. The default rendered markup stays the
  same.
- Document `{{ form.media }}` as the primary way to include the widget's CSS and
  JS in README and the example project. The `clearable_widget_css.html` /
  `clearable_widget_js.html` include templates stay as an alternative for pages
  that cannot render `{{ form.media }}`.

## Capabilities

### New Capabilities

- `clearable-input`: the `ClearableInput` form widget - its rendered markup,
  how it is rendered (form renderer, template), and how it declares and ships
  its static assets.

### Modified Capabilities

None (no existing specs).

## Impact

- Code: `src/clearable_widget/widgets.py`,
  `src/clearable_widget/templates/clearable_widget/input.html`.
- Docs: `README.rst`, `CHANGES.rst`; example project templates under
  `example/templates/`.
- Tests: `tests/test_widgets.py` gains coverage for import with manifest
  storage, renderer usage and media paths.
- No new dependencies; supported Django versions unchanged (5.2+).
