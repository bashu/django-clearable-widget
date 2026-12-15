from django import forms
from django.conf import settings


class MediaMixin:
    @property
    def media(self) -> forms.Media:
        # Read DEBUG on each access, not at import: readable files in development,
        # minified ones otherwise. Relative paths: Django resolves them through the
        # static files storage when the media is rendered. Resolving them here would
        # fail before ``collectstatic`` when manifest storage is used.
        suffix = "" if settings.DEBUG else ".min"
        return forms.Media(
            css={"screen": (f"clearable_widget/css/clearable{suffix}.css",)},
            js=(f"clearable_widget/js/clearable{suffix}.js",),
        )


class ClearableInput(MediaMixin, forms.TextInput):
    """Text input with a control that clears the field."""

    template_name = "clearable_widget/input.html"
