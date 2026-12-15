## MODIFIED Requirements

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
