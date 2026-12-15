# clearable-input Specification

## Purpose

Provides a text input form widget with a clear control that empties the field,
rendered through Django's form rendering and shipped with its own CSS and JS.

## Requirements

### Requirement: Rendered markup
The widget SHALL render a text input wrapped in a container with the
`clear-holder` class, followed by a clear control: a `button` of type `button`
with the `clear-helper` class and the `hidden` attribute. The input SHALL keep
the name, value and attributes Django gives a plain text input, with the value
HTML-escaped.

#### Scenario: Field with a value
- **WHEN** the widget is rendered with name `field`, value `test` and id `id_field`
- **THEN** the output is a `clear-holder` container holding `<input type="text" name="field" value="test" id="id_field">` followed by the `clear-helper` button with the `hidden` attribute

#### Scenario: Empty field
- **WHEN** the widget is rendered with value `None`
- **THEN** the input has no `value` attribute

#### Scenario: Value with HTML
- **WHEN** the widget is rendered with value `<b>`
- **THEN** the input's value is rendered as `&lt;b&gt;`

### Requirement: Rendering through the form renderer
The widget SHALL be rendered entirely by the form renderer it is given, or the
project's `FORM_RENDERER` when none is given, including the wrapper template.

#### Scenario: Custom renderer passed by the form
- **WHEN** the widget is rendered with an explicit renderer
- **THEN** that renderer renders the wrapper template

#### Scenario: Project-level template override
- **WHEN** `FORM_RENDERER` is `TemplatesSetting` and the project provides its own `clearable_widget/input.html`
- **THEN** the widget is rendered with the project's template

### Requirement: Overridable template context
The wrapper template `clearable_widget/input.html` SHALL receive Django's
standard widget context (`widget` with `name`, `value`, `attrs`, `type` and
`template_name`), so an override can render the input itself.

#### Scenario: Override renders the input from context
- **WHEN** an overriding template uses `widget.name` and `widget.value`
- **THEN** they hold the field's name and formatted value

### Requirement: No static storage access on import
Importing the package and loading the Django app SHALL NOT access static files
storage, so the project starts regardless of whether static files have been
collected.

#### Scenario: Manifest storage before collectstatic
- **WHEN** `ManifestStaticFilesStorage` is configured, `DEBUG` is `False` and no manifest exists
- **THEN** `django.setup()` and importing `clearable_widget` succeed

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

### Requirement: Accessible clear control
The clear control SHALL be operable from the keyboard, SHALL NOT submit the
form it is in, and SHALL expose a translatable accessible name ("Clear" in
English). Its visible icon SHALL be hidden from assistive technology.

#### Scenario: Accessible name
- **WHEN** the widget is rendered with the active language English
- **THEN** the clear button has `aria-label="Clear"` and its `×` icon is inside an element with `aria-hidden="true"`

#### Scenario: Pressing the control inside a form
- **WHEN** a user activates the clear button with Enter or Space inside a form
- **THEN** the field is emptied, focus moves to the field and the form is not submitted

### Requirement: Clear control visibility
The clear control SHALL be shown only while the field has a value and is
neither `readonly` nor `disabled`, using the `hidden` attribute, so a hidden
control is also out of the tab order and the accessibility tree. Activating
the control SHALL NOT empty a `readonly` or `disabled` field.

#### Scenario: Pre-filled field on page load
- **WHEN** a page loads with the field pre-filled
- **THEN** the clear button has no `hidden` attribute

#### Scenario: Field emptied
- **WHEN** the user clears the field by typing or with the clear button
- **THEN** the clear button gets the `hidden` attribute

#### Scenario: Pre-filled readonly or disabled field
- **WHEN** a page loads with the field pre-filled and `readonly` or `disabled`
- **THEN** the clear button has the `hidden` attribute

#### Scenario: Field made readonly after page load
- **WHEN** a pre-filled field becomes `readonly` or `disabled` after the page loaded and the user activates the still visible clear button
- **THEN** the field keeps its value and the clear button gets the `hidden` attribute

### Requirement: No global style side effects
The widget's stylesheet SHALL only style elements of the widget itself and
SHALL NOT define rules for generic class names such as `.hidden`.

#### Scenario: Page with its own hidden class
- **WHEN** a page including the widget's CSS uses an element with class `hidden` outside the widget
- **THEN** the widget's stylesheet applies no rule to that element

### Requirement: Fields added after page load
The clear control of a field added to the page after load (for example, a
formset row cloned by the Django admin, or markup inserted by ajax) SHALL
behave as for a field present on load, without the page calling anything.

#### Scenario: Admin inline row added
- **WHEN** the user clicks "Add another" in a Django admin inline whose field uses the widget, and types into the new row's field
- **THEN** the new row's clear button loses the `hidden` attribute
- **AND** activating it empties the field, moves focus to it and dispatches `cleared.clearable` once

#### Scenario: Cloned row on another page
- **WHEN** a page clones a row holding the widget, renames its fields and inserts it, without calling anything
- **THEN** typing into the clone's field shows its clear button and activating it empties the clone's field only

### Requirement: Refreshing clear controls
The script SHALL expose `window.clearable(root)`, which updates the
visibility of the clear controls inside `root` (the whole document when
omitted) to their fields' current values.

#### Scenario: Value set by a script
- **WHEN** a page sets a field's value from a script and calls `window.clearable(row)`
- **THEN** the field's clear button matches the new value

### Requirement: Clearing notifies listeners
When the clear control empties a field, it SHALL dispatch on the field, in this
order, bubbling `input` and `change` events and then a bubbling
`cleared.clearable` custom event whose `detail` is the field.

#### Scenario: Field inside a form
- **WHEN** the user activates the clear control of a field inside a form
- **THEN** listeners on the field receive `input`, `change` and `cleared.clearable`, once each and in that order
- **AND** a `cleared.clearable` listener on the form receives the event with the field as `detail`

#### Scenario: Field outside a form
- **WHEN** the user activates the clear control of a field that is not inside a form
- **THEN** a `cleared.clearable` listener on the document receives the event with the field as `detail`

#### Scenario: Field not editable
- **WHEN** the clear control is activated on a field that is `readonly` or `disabled`
- **THEN** no `input`, `change` or `cleared.clearable` event is dispatched
