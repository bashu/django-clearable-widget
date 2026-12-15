## ADDED Requirements

### Requirement: Fields added after page load
The clear control of a field added to the page after load (for example, a
formset row cloned by the Django admin, or markup inserted by ajax) SHALL
behave as for a field present on load, without the page calling anything.

#### Scenario: Admin inline row added
- **WHEN** the user clicks "Add another" in a Django admin inline whose field uses the widget, and types into the new row's field
- **THEN** the new row's clear button loses the `hidden` attribute
- **AND** activating it empties the field, moves focus to it and dispatches `cleared.clearable` on the form once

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
