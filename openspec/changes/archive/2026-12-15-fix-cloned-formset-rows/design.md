# Design

## Context

See proposal.md - Why. Relevant facts, checked in Django 6.1
(`contrib/admin/static/admin/js/inlines.js`) and `clearable.ts`:

- "Add another" clones the `#<prefix>-empty` row with jQuery `clone(true)`:
  DOM attributes are copied, natively added event listeners are not;
  `updateElementIndex` then rewrites `id`, `name` and `for`.
- `clearable.ts` binds every `.clear-holder input` on load: it marks the input
  with `data-clearable-bound`, adds a `click` listener to the holder's
  `.clear-helper` and `keyup` / `change` / `input` listeners to the input.
- `input`, `change`, `keyup` and `click` all bubble; a button activated with
  Enter or Space fires `click`.
- The same fix was made in django-charsleft-widget (archived change
  `2026-12-15-fix-cloned-formset-rows` there).

## Goals / Non-Goals

**Goals:**
- Fields added after page load, cloned admin inline rows included, work
  without any call from the page.
- No per-field bound state to keep track of.

**Non-Goals:**
- Automated JS tests; the project has none.
- Any change to when the control is shown or what activating it does.

## Decisions

### D1: Delegated listeners on the document

Registered once when the script loads:

- `input`, `change` and `keyup`: when the target is an `input` inside a
  `.clear-holder`, update that holder's clear control.
- `click`: when the target is inside a `.clear-helper` in a `.clear-holder`,
  clear that holder's field, with the existing checks (editable field) and
  effects (hide the control, focus the field, `cleared.clearable` on the
  form).

The holder's field and control are looked up from the holder
(`holder.querySelector("input")`, `holder.querySelector(".clear-helper")`),
so a cloned and renamed row needs nothing from its template.

Alternative: keep per-field binding and track bound fields in a `WeakSet`,
skip the `__prefix__` template and bind rows on the admin's `formset:added`
event - works, but needs bound-state bookkeeping and an admin-specific hook;
rejected for the same reasons in django-charsleft-widget.

### D2: `window.clearable(root)` refreshes the controls

It keeps its signature (`root` optional, the document by default) and updates
the visibility of the controls of every `.clear-holder` in `root`. The script
calls it when the DOM is ready, so pre-filled fields show their control.
Calling it again only recomputes visibility.

## Risks / Trade-offs

- [A page that stops propagation of these events from the field or the
  button breaks the control] -> unusual; a page can still call
  `window.clearable(row)` to fix the visibility.
- [The document listeners run for every input and click on the page] -> one
  `closest(".clear-holder")` lookup per event, which returns at once
  elsewhere.
- [Code reading `data-clearable-bound` breaks] -> undocumented internal
  attribute; mentioned in `CHANGES.rst`.

## Migration Plan

None: a script fix shipped with the next release. Pages that already call
`window.clearable(row)` keep working.
