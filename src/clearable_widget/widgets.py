from django import forms


class MediaMixin:
    # Relative paths: Django resolves them through the static files storage when the
    # media is rendered. Resolving them here would run at import time and fail before
    # ``collectstatic`` when manifest storage is used.
    class Media:  # pylint: disable=C1001
        css = {"screen": ("clearable_widget/css/clearable.min.css",)}
        js = ("clearable_widget/js/clearable.min.js",)


class ClearableInput(MediaMixin, forms.TextInput):
    """Text input with a control that clears the field."""

    template_name = "clearable_widget/input.html"
