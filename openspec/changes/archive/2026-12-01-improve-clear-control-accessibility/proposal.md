# Proposal

## Why

The clear control is a `<span>X</span>`: keyboard users cannot reach or press
it, and screen readers announce it as the letter "X" with no role. Its
visibility is toggled with a global `.hidden { display: none; }` rule that the
widget's CSS applies to the whole page, where it can clash with other
libraries' `.hidden` classes. The stylesheet also still carries IE6/7 hacks.
Release 3.0.0 already breaks template overrides, so markup changes land there
too.

## What Changes

- **BREAKING** (markup): the clear control becomes
  `<button type="button" class="clear-helper" aria-label="Clear">` with a
  decorative `×` icon hidden from assistive technology. The label is
  translatable. Projects styling `.clear-helper` may need to reset default
  button styles.
- **BREAKING** (CSS): the control is hidden with the `hidden` attribute while
  the field is empty; the global `.hidden` rule is removed from the widget's
  stylesheet.
- Remove IE6/7 hacks (`*display`, `zoom`, `-moz-inline-stack`) from the
  stylesheet.
- Add a `just minify` recipe that rebuilds `clearable.min.js` and
  `clearable.min.css` with the `minify` CLI, and rebuild both files.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `clearable-input`: the rendered markup of the clear control changes (button,
  accessible label, `hidden` attribute); new requirements for keyboard and
  screen reader access, visibility tied to the field's value, and no global CSS
  side effects.

## Impact

- Code: `src/clearable_widget/templates/clearable_widget/input.html`,
  `src/clearable_widget/static/clearable_widget/js/clearable.js`,
  `src/clearable_widget/static/clearable_widget/css/clearable.css` and their
  `.min.*` builds.
- Tooling: `justfile` (`minify` recipe); the `minify` CLI is needed only to
  rebuild assets, not to use or test the package.
- Docs: `CHANGES.rst` (Unreleased, to ship as 3.0.0).
- Tests: `tests/test_widgets.py` expected markup.
- No new Python dependencies. Translations of the label are not shipped yet
  (`locale/` is empty); the label is only marked for translation.
