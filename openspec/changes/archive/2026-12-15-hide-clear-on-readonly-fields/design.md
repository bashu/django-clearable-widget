# Design

## Context

`ts/clearable.ts` sets `helper.hidden = !field.value` on load and on `keyup`,
`change` and `input`; the click handler empties the field unconditionally. The
template renders the button with `hidden` and leaves visibility to the script.

## Goals / Non-Goals

**Goals:**
- Never empty a non-editable field through the control.

**Non-Goals:**
- Reacting to `readonly`/`disabled` toggled by other scripts at the moment it
  happens (no `MutationObserver`); the click guard covers it.
- Server-side handling in the template: visibility stays in the script.

## Decisions

### D1: Editability checked in the script, at toggle and at click

`toggle` hides the control when `!field.value || field.readOnly || field.disabled`.
The click handler first checks `field.readOnly || field.disabled`; if so, it only
calls `toggle` and returns, without emptying, focusing or dispatching
`cleared.clearable`.

Alternative: skip the button in `input.html` when `widget.attrs` has
`readonly` or `disabled` - covers only server-rendered state, and an override
of the template would lose it; the script check is needed anyway.

## Risks / Trade-offs

- [A field made editable again by another script keeps the control hidden until
  the next `keyup`/`change`/`input`] -> acceptable; calling `clearable()` again
  does not rebind, so such scripts can dispatch `change` on the field.
