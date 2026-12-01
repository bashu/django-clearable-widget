# Spec Delta

## MODIFIED Requirements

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

## ADDED Requirements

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
The clear control SHALL be shown only while the field has a value, using the
`hidden` attribute, so a hidden control is also out of the tab order and the
accessibility tree.

#### Scenario: Pre-filled field on page load
- **WHEN** a page loads with the field pre-filled
- **THEN** the clear button has no `hidden` attribute

#### Scenario: Field emptied
- **WHEN** the user clears the field by typing or with the clear button
- **THEN** the clear button gets the `hidden` attribute

### Requirement: No global style side effects
The widget's stylesheet SHALL only style elements of the widget itself and
SHALL NOT define rules for generic class names such as `.hidden`.

#### Scenario: Page with its own hidden class
- **WHEN** a page including the widget's CSS uses an element with class `hidden` outside the widget
- **THEN** the widget's stylesheet applies no rule to that element
