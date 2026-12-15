## ADDED Requirements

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

## MODIFIED Requirements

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
