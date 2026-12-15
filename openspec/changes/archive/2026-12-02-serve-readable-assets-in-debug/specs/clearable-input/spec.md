## MODIFIED Requirements

### Requirement: Declared static assets
The widget SHALL declare its CSS (media `screen`) and its JS as form media,
with URLs resolved through the configured static files storage when the media
is rendered. Both SHALL be the unminified files when Django's `DEBUG` setting
is true at the time the media is built, and the minified files otherwise.

#### Scenario: Media rendered with default storage
- **WHEN** a form using the widget renders `{{ form.media }}` with `STATIC_URL = "/static/"` and `DEBUG = False`
- **THEN** the output links `/static/clearable_widget/css/clearable.min.css` for `screen` and `/static/clearable_widget/js/clearable.min.js`

#### Scenario: Media rendered in debug mode
- **WHEN** a form using the widget renders `{{ form.media }}` with `STATIC_URL = "/static/"` and `DEBUG = True`
- **THEN** the output links `/static/clearable_widget/css/clearable.css` for `screen` and `/static/clearable_widget/js/clearable.js`

#### Scenario: Media rendered with manifest storage
- **WHEN** `ManifestStaticFilesStorage` is configured, `DEBUG` is `False` and static files are collected
- **THEN** the media URLs use the hashed file names from the manifest
