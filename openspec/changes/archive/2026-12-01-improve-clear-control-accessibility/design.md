# Design

## Context

See proposal.md - Why. Current state:

- `clearable_widget/input.html` renders
  `<span class="clear-helper hidden">X</span>` after the input.
- `clearable.js` toggles the `hidden` class (`classList.toggle("hidden", ...)`)
  on input events and adds it on click; it also dispatches `cleared.clearable`.
- `clearable.css` styles `.clear-helper` as an inline block pulled over the
  input with a negative margin and defines a page-wide `.hidden` rule.
- The `.min.*` files are committed; there is no build step in the repository.
- The project has no JavaScript test setup.

## Goals / Non-Goals

**Goals:**
- A native, keyboard-operable control with a translatable accessible name.
- Visibility handled without any page-wide CSS rule.
- Same look as before for projects that do not restyle the control.
- A repeatable way to rebuild the minified assets.

**Non-Goals:**
- Shipping translations (the label is only marked for translation).
- Changing how the control is positioned (negative margin stays).
- Changing the `cleared.clearable` event or the `window.clearable` API.
- A JavaScript test setup.

## Decisions

### D1: Native `<button type="button">`

```
<button type="button" class="clear-helper" aria-label="{% translate "Clear" %}" hidden><span aria-hidden="true">×</span></button>
```

A native button gives focus, Enter/Space activation and the button role for
free; `type="button"` keeps it from submitting the surrounding form. The
accessible name comes from `aria-label` only, the icon is `aria-hidden`, so the
`×` (U+00D7) is not read out as "times".

Alternatives:
- `<span role="button" tabindex="0">` plus key handlers - re-implements what the
  native element does.
- Visually hidden text instead of `aria-label` - needs a utility class in our
  CSS; `aria-label` is enough for a single word.

### D2: `hidden` attribute for visibility

JS sets `helper.hidden = !field.value` on input events and `helper.hidden = true`
on click. The template renders the button with `hidden`, JS reveals it for
pre-filled fields on load (as today).

`.clear-helper { display: inline-block }` would override the browser's
`[hidden] { display: none }`, so the stylesheet adds
`.clear-helper[hidden] { display: none; }`. The page-wide `.hidden` rule is
removed.

Alternatives:
- A widget-scoped class (`.clear-helper.is-hidden`) - fixes the clash, but a
  hidden element still needs extra work to leave the accessibility tree.
- Pure CSS with `:placeholder-shown` - forces a `placeholder` on every field.

### D3: Button style reset

To keep the current look, `.clear-helper` adds a minimal reset:
`border: 0; background: none; padding: 0; font: inherit; color: inherit;`.
Existing rules (`cursor`, `width`, `margin-left`, `text-align`,
`vertical-align`, `font-weight`) stay. IE hacks (`*display`, `zoom`,
`display: -moz-inline-stack`) are removed.

### D4: Minification with the `minify` CLI

A `just minify` recipe runs `minify -o <file>.min.<ext> <file>.<ext>` for the JS
and CSS. The `.min.*` outputs stay committed, so neither the package build nor
CI needs the tool. The recipe's comment names the tool and its home page.

Alternatives: rcssmin/rjsmin as dev dependencies - pure Python, but no name
mangling (larger output) and regex-based rather than a parser.

### D5: Verification

- `test_render` asserts the exact markup, which covers the button, `type`,
  `hidden`, `aria-label` (English) and the `aria-hidden` icon.
- JavaScript behavior (keyboard activation, no submit, visibility, focus) is
  checked by hand in the example project; adding a JS test setup is out of
  scope.

## Risks / Trade-offs

- [Projects styling `.clear-helper` see default button styles leak through]
  -> the reset in D3 covers the usual properties; BREAKING note in CHANGES.rst.
- [Projects relying on the page-wide `.hidden` rule from our CSS lose it] ->
  BREAKING note in CHANGES.rst.
- [Custom JS that toggled the `hidden` class on `.clear-helper` stops working]
  -> BREAKING note; the `cleared.clearable` event is unchanged.
- [Contributors without `minify` cannot rebuild assets] -> recipe comment points
  to the tool; outputs are committed.

## Migration Plan

Ships in 3.0.0 together with the template context change. Rollback: pin 2.x.
