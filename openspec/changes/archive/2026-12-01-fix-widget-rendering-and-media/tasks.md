# Tasks

## 1. Media without import-time side effects

- [x] 1.1 Add a test that reloads `clearable_widget.widgets` (`importlib.reload`) with `ManifestStaticFilesStorage`, `DEBUG=False` and no manifest; verify it fails on the current code with `Missing staticfiles manifest entry`
- [x] 1.2 Replace `staticfiles_storage.url()` calls in `MediaMixin.Media` with relative static paths (design D1); verify the test from 1.1 passes
- [x] 1.3 Add tests for rendered media: default storage yields `/static/clearable_widget/...` URLs, manifest storage with collected files yields hashed names; verify both pass
- [x] 1.4 Add a CHANGES.rst entry for the import-time crash fix; verify the entry renders (`python -m docutils CHANGES.rst` or equivalent) without warnings

## 2. Rendering through the form renderer

- [x] 2.1 Add a test that renders the widget with an explicit renderer and asserts the renderer rendered `clearable_widget/input.html`; verify it fails on the current code
- [x] 2.2 Set `template_name = "clearable_widget/input.html"`, remove the `render()` override and rewrite the template to include `django/forms/widgets/input.html` inside the wrapper (design D2); verify 2.1 and the existing `test_render` cases pass unchanged
- [x] 2.3 Add a test that a template override receives the standard widget context (`widget.name`, `widget.value`); verify it passes
- [x] 2.4 Add a BREAKING CHANGES.rst entry for template overrides with a migration snippet; verify it matches the shipped template

## 3. Documentation and example

- [x] 3.1 Update README "Setup" to use `{{ form.media }}` and describe the include templates as the alternative (design D3); verify the README renders without docutils warnings
- [x] 3.2 Switch `example/templates/site_base.html` / `homepage.html` to `{{ form.media }}`; verify the example homepage loads the CSS and JS once and the clear control works (`python example/manage.py runserver`, manual check)

## 4. Integration

- [x] 4.1 Run the full test suite (`pytest`) and `mypy`; verify both pass
- [x] 4.2 Run `openspec validate fix-widget-rendering-and-media --strict`; verify it passes

## Workflow follow-up

- Archive the change after implementation and review.
- Pick the release version (2.1.0 vs 3.0.0) at release time.
