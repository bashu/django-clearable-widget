# Design

## Context

See proposal.md - Why. Current state:

- `src/clearable_widget/static/clearable_widget/js/clearable.js` is a
  hand-written classic script (an IIFE, no modules) loaded with a plain
  `<script>` tag via the widget's `Media`.
- `just minify` builds `clearable.min.js` and `clearable.min.css` with the
  `minify` CLI; both outputs are committed.
- `tsc` 6.0.2 is available from MacPorts, with the DOM type definitions.
  No npm project exists, and none is wanted.

## Goals / Non-Goals

**Goals:**
- `static/clearable_widget/ts/clearable.ts` is the single source of the script; `clearable.js` is
  generated from it.
- Strict type checking, so `null` and element-type mistakes are compile errors.
- Generated code stays readable and behaves exactly like the current script.

**Non-Goals:**
- Bundling, ES modules or an npm/`package.json` setup.
- Changing behaviour, markup, the `cleared.clearable` event or
  `window.clearable`.
- JavaScript tests.
- Running `tsc` in CI (outputs are committed, as with minification).

## Decisions

### D1: Source in `static/clearable_widget/ts/`, excluded from the build

The source lives at `src/clearable_widget/static/clearable_widget/ts/clearable.ts`, next to the `js/` and `css/` it
belongs with, as small Django libraries usually keep their assets inside the
package's `static/` directory. Repository-root frontend directories (`client/`,
`web/`) are a pattern of large applications with a full frontend build, which
this package does not have.

Inside `src/` hatchling would ship the file in both the wheel and the sdist, so
`pyproject.toml` excludes the directory for all targets:

```toml
build.exclude = [ "src/clearable_widget/static/clearable_widget/ts" ]
```

Verified with a spike on a copy of the repository: with the line, `uv build`
produces a wheel and sdist without `ts/`; without it, both contain
`ts/clearable.ts`.

Alternative: a top-level `assets/` directory - nothing to exclude, but the
source sits away from the static files it produces.

### D2: Classic script, not a module

The file has no `import`/`export`, so TypeScript treats it as a global script
and emits a plain IIFE, which a `<script>` tag can load as today. The global
`window.clearable` is declared by extending the built-in `Window` interface at
the top of the file:

```ts
interface Window {
    clearable: (root?: ParentNode) => void;
}
```

Verified with a spike: `tsc` compiles this to a plain script and erases the
interface. `tsc` adds `"use strict"` at the top of the output itself (strict
mode), so the hand-written `"use strict"` inside the IIFE is dropped.

Alternative: an ES module with `type="module"` - changes how the asset is
loaded and how `Media` renders it; out of scope.

### D3: `tsconfig.json`

```json
{
  "compilerOptions": {
    "strict": true,
    "target": "es2020",
    "lib": ["es2020", "dom"],
    "types": [],
    "rootDir": "src/clearable_widget/static/clearable_widget/ts",
    "outDir": "src/clearable_widget/static/clearable_widget/js"
  },
  "include": ["src/clearable_widget/static/clearable_widget/ts/*.ts"]
}
```

- `strict`: the point of the exercise; turns on null checks and more.
- `target: es2020`: the current script already uses ES2015+ (arrow functions,
  `const`, `closest`); ES2020 keeps `??` and `?.` as written, so the output
  reads like the source.
- `lib: dom`: browser types (`HTMLInputElement`, `CustomEvent`, ...).
- `types: []`: do not pull in any globally installed `@types/*` packages.

### D4: Typing the existing code

The port keeps the structure (`toggle`, `bind`, `clearable`, `ready`) and adds
types where the strict checker needs them:

- `bind(field: HTMLInputElement)`; `querySelectorAll<HTMLInputElement>` so the
  `forEach` callback receives typed inputs.
- `field.parentNode` is `ParentNode | null`; narrow with a check before
  calling `querySelector<HTMLButtonElement>(".clear-helper")`.
- `CustomEvent<HTMLInputElement>` for `cleared.clearable`, documenting what
  `detail` carries.
- `ready(callback: () => void)`.

### D5: Build recipe

A `just tsc` recipe runs `tsc -p .` and then `just minify`. `tsc` exits
non-zero on type errors, so a broken source never reaches the minified file.

## Risks / Trade-offs

- [Generated `clearable.js` differs in formatting from the hand-written one]
  -> acceptable; review the diff once for behavioural equivalence.
- [Someone edits `clearable.js` by hand and the next build overwrites it]
  -> a header comment in `clearable.ts` (kept by `tsc`) says the JS is
  generated.
- [`tsc` is a MacPorts install, not pinned] -> outputs are committed; the
  recipe comment names the tool. Pinning is not needed for a 50-line script.

## Migration Plan

None for users: the shipped files and behaviour are unchanged.
