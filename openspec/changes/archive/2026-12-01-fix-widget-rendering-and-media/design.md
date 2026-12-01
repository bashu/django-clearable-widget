# Design

## Context

See proposal.md - Why. Current state of `src/clearable_widget/widgets.py`:

- `MediaMixin.Media` builds asset URLs with `staticfiles_storage.url()` in the
  class body. `clearable_widget/__init__.py` imports `widgets`, so this runs in
  `django.setup()` for every project that installs the app.
- `ClearableInput.render()` calls `super().render()` (form renderer) and then
  wraps the result with `render_to_string("clearable_widget/input.html", ...)`
  (template engine directly, renderer dropped). The template receives the
  pre-rendered input as a string plus an unused `name`.

## Goals / Non-Goals

**Goals:**
- No side effects at import time.
- Use the standard widget rendering path, so the widget behaves like Django's
  built-in widgets towards renderers and template overrides.
- Keep the default rendered markup byte-compatible where practical, so the JS
  and CSS need no change.

**Non-Goals:**
- Accessibility of the clear control (`<span>X</span>` -> button, label,
  translation) - a separate change.
- Changes to `clearable.js` / `clearable.css`.
- Removing the standalone include templates.

## Decisions

### D1: Relative paths in `Media`

Declare `css = {"screen": ("clearable_widget/css/clearable.min.css",)}` and
`js = ("clearable_widget/js/clearable.min.js",)`. Django's `Media.absolute_path()`
passes relative paths through `static()` when the media is rendered, which uses
`staticfiles_storage` and yields hashed names under manifest storage.

Alternatives:
- Lazy `media` property calling `staticfiles_storage.url()` - same result, more
  code, reimplements what `Media` already does.
- Keep the class body and catch `ValueError` - hides the problem and still
  freezes the URL at import.

`MediaMixin` is kept as the holder of `Media` (it is part of the importable
surface), only its contents change.

### D2: `template_name` instead of overriding `render()`

Set `template_name = "clearable_widget/input.html"` on `ClearableInput` and drop
the `render()` override. The template wraps Django's own input template:

```
<div class="clear-holder">{% include "django/forms/widgets/input.html" %}<span class="clear-helper hidden">X</span></div>
```

`Widget.render()` then renders it via the given renderer (or `FORM_RENDERER`)
with the standard `get_context()` context. The `value is None -> ""` conversion
is dropped: `format_value()` already maps `None` to "no value attribute", which
is the current output.

Alternatives:
- Keep `render()` but call `renderer.render()` for the wrapper - fixes the
  renderer bug but keeps a non-standard context and a custom code path.
- New template name (e.g. `clearable_widget/widgets/clearable.html`) to avoid
  breaking existing overrides - existing overrides would then be ignored
  silently instead of failing visibly; rejected.

### D3: Docs point to `{{ form.media }}`

README "Setup" and the example's `site_base.html` / `homepage.html` switch to
`{{ form.media }}`. The include templates are mentioned as the alternative for
pages that render the widget outside a form with media (e.g. hand-written
markup).

### D4: Tests

- Import check reloads `clearable_widget.widgets` with `importlib.reload()`
  under manifest storage, `DEBUG=False` and an empty `STATIC_ROOT`: the module
  is already imported in the pytest process, and reloading re-runs the `Media`
  class body. A subprocess would also cover `django.setup()`, but needs the
  settings passed as a code string; the reload is enough for this bug.
- Renderer check: render with a renderer stub/subclass and assert it rendered
  `clearable_widget/input.html`.
- Media check: compare `str(ClearableInput().media)` (or its `_css`/`_js`
  rendering) against expected URLs; manifest case uses a temporary
  `STATIC_ROOT` populated by `collectstatic`.
- Existing `test_render` cases stay as the markup contract.

## Risks / Trade-offs

- [Projects overriding `clearable_widget/input.html` get a dict in `{{ widget }}`]
  -> mark as BREAKING in CHANGES.rst with a migration snippet (include
  `django/forms/widgets/input.html`).
- [Whitespace of rendered markup may differ (trailing newline)] -> keep
  `test_render` exact; adjust the template's trailing newline to match current
  output.
- [`TemplatesSetting` renderer needs `django.forms` in `INSTALLED_APPS` or
  forms templates in `DIRS` to find `django/forms/widgets/input.html`] -> same
  requirement as any Django widget; no action.

## Migration Plan

Ship in the next release with the BREAKING note. Rollback: pin the previous
version. No data or settings migration.

## Open Questions

- Version number of the release (2.1.0 vs 3.0.0 given the template-context
  break) - decided at release time; does not affect the work.
