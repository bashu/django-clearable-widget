Changes
-------

Unreleased
~~~~~~~~~~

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

      {% spaceless %}
        <div class="clear-holder">{% include "django/forms/widgets/input.html" %}<span class="clear-helper hidden">X</span></div>
      {% endspaceless %}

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
