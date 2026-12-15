Changes
-------

4.0.0 (2026-12-15)
~~~~~~~~~~~~~~~~~~

* With ``DEBUG = True`` the widget's form media now loads the readable
  ``clearable.js`` and ``clearable.css`` instead of the minified files, which
  are still used otherwise. The bundled ``clearable_widget_js.html`` and
  ``clearable_widget_css.html`` templates keep loading the minified files.
* Fixed the clear control emptying ``readonly`` and ``disabled`` fields: it is
  no longer shown for them and does nothing if the field became read-only
  after the page loaded.
* Fixed the clear control in fields added after page load, such as rows
  added with "Add another" in a Django admin inline: the clone was taken for
  an already bound field and had no event handlers. The script now listens
  on the document instead of binding each field, so such fields work without
  any call. ``window.clearable(element)`` now only updates the visibility of
  the clear controls, for values set by a script. The script no longer sets
  the ``data-clearable-bound`` attribute.
* Fixed the clear control overlapping the text of ``email``, ``url`` and other
  input types, and of fields on pages with a larger font: the field now keeps
  room for the control whatever its type, and the control is placed over the
  field's right end with sizes in ``em`` instead of fixed pixel offsets.
* Clearing a field with the clear control now dispatches ``input`` and
  ``change`` on the field, as a user edit would, so listeners on the field
  see the empty value.
* **Backwards incompatible** for code that checks ``event.target`` of
  ``cleared.clearable``: the event is now dispatched on the field instead of
  its form. It still bubbles to the form, with the field as ``detail``, and
  is now dispatched for fields outside a form too.

3.0.0 (2026-12-01)
~~~~~~~~~~~~~~~~~~

* Fixed a crash on startup with ``ManifestStaticFilesStorage`` and
  ``DEBUG = False`` before ``collectstatic`` had run: the widget no longer
  looks up its static file URLs when the package is imported, so every
  ``manage.py`` command, including ``collectstatic`` itself, starts again.
* The widget is now rendered by the form renderer (``FORM_RENDERER`` or the
  renderer the form passes in), like Django's own widgets.
* **Backwards incompatible** for projects that override
  ``clearable_widget/input.html``: the template now gets Django's standard
  widget context, where ``widget`` is a dict with ``name``, ``value``,
  ``attrs`` and so on, instead of the already rendered input; ``name`` is
  gone. Render the input by including Django's template, as the shipped
  template does:

  .. code-block:: html+django

      {% load i18n %}

      {% spaceless %}
        <div class="clear-holder">
          {% include "django/forms/widgets/input.html" %}
          <button type="button" class="clear-helper" aria-label="{% translate "Clear" %}" hidden>
            <span aria-hidden="true">×</span>
          </button>
        </div>
      {% endspaceless %}

* **Backwards incompatible**: the clear control is now a
  ``<button type="button">`` instead of a ``<span>``, so it can be reached and
  pressed from the keyboard. It has a translatable ``aria-label`` ("Clear"),
  and its ``×`` icon is hidden from screen readers. The stylesheet resets the
  default button look; if you style ``.clear-helper`` yourself, check that
  borders, background and padding still look right.
* **Backwards incompatible**: the clear control is shown and hidden with the
  ``hidden`` attribute instead of the ``hidden`` class. The widget's stylesheet
  no longer defines a page-wide ``.hidden { display: none; }`` rule; add one
  to your own CSS if your pages relied on it. Custom scripts that toggled the
  ``hidden`` class on ``.clear-helper`` should set ``element.hidden`` instead.
* Removed Internet Explorer 6/7 workarounds from the stylesheet.
* Added a Russian translation.

2.0.0 (2026-11-14)
~~~~~~~~~~~~~~~~~~

* Removed Jinja2 support: the ``USE_JINJA`` setting is no longer recognised
  and the ``clearable_widget/input.jinja`` template is gone; the widget
  always renders ``clearable_widget/input.html``.
* Moved the package to a ``src`` layout and switched the build backend from
  setuptools to hatchling; tests moved to a top-level ``tests`` directory.
* Shipped a ``py.typed`` marker, so type checkers now use the package's
  inline type hints.

1.3.0 (2026-10-10)
~~~~~~~~~~~~~~~~~~

* Dropped Python 3.10 support; 3.11 is now the minimum required version.

1.2.0 (2026-09-08)
~~~~~~~~~~~~~~~~~~

* Dropped the jQuery dependency; ``clearable.js`` is now plain vanilla JS.

1.1.0 (2026-08-14)
~~~~~~~~~~~~~~~~~~

* Dropped Python <3.10 / Django <5.2 support; added Django 6.0 / 6.1 support.
* Moved the Jinja2 template into ``clearable_widget/jinja2/`` so it's genuinely
  served by the Jinja2 backend instead of silently falling through to DjangoTemplates.
* Fixed the clear button staying hidden on pre-filled fields until the first keystroke.
* Fixed a dead ``if (form)`` check in ``clearable.js`` that never actually guarded anything.

1.0.0 (2021-11-30)
~~~~~~~~~~~~~~~~~~

* Added Django 3+ support.
* Dropped Python 2.7 support.
* Dropped Django 1.10 / 1.11 support.
