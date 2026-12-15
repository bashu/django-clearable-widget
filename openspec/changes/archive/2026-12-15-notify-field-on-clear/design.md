# Design

## Context

`clear()` in `ts/clearable.ts` hides the control, sets `field.value = ""`,
focuses the field and dispatches `cleared.clearable` on `field.closest("form")`
if there is one. The script itself listens for `input` and `change` on the
document to update the control's visibility.

## Goals / Non-Goals

**Goals:**
- Code listening on the field sees the clear like a user edit.

**Non-Goals:**
- Making the event look trusted: `isTrusted` stays `false` for script-made
  events.
- Documenting `cleared.clearable` in the README; it is not documented today.

## Decisions

### D1: Dispatch `input`, `change`, then `cleared.clearable`, on the field

After `field.value = ""` and `field.focus()`:

```ts
field.dispatchEvent(new Event("input", { bubbles: true }));
field.dispatchEvent(new Event("change", { bubbles: true }));
field.dispatchEvent(new CustomEvent("cleared.clearable", { detail: field, bubbles: true }));
```

`input` then `change` is the order a browser uses for a user edit. The
script's own `input`/`change` listener receives them and hides the control,
so `clear()` need not set `hidden` itself; it keeps doing so, so the control
is hidden even if a page stops propagation.

`cleared.clearable` comes last, so its listeners see a field whose `input` and
`change` listeners have already run.

Alternative: keep `cleared.clearable` on the form and dispatch on the field only
when there is no form - two targets for one event; rejected.

### D2: No events on a non-editable field

The existing early return for `readonly`/`disabled` fields stays before any
dispatch.

## Risks / Trade-offs

- [`event.target` of `cleared.clearable` changes from the form to the field] ->
  noted as breaking in `CHANGES.rst`; listeners on the form still receive it.
- [Listeners on `input`/`change` now also run on a clear, e.g. autosave] ->
  intended: the value did change.
