import importlib
import re
from pathlib import Path
from typing import Any

from django.core.management import call_command
from django.forms.renderers import DjangoTemplates
from django.http import HttpRequest

import pytest
from pytest_django import Settings
from pytest_django.asserts import assertHTMLEqual

from clearable_widget import widgets
from clearable_widget.widgets import ClearableInput


class RecordingRenderer(DjangoTemplates):
    def __init__(self) -> None:
        super().__init__()
        self.template_names: list[str] = []

    def render(
        self,
        template_name: str,
        context: dict[str, Any],
        request: HttpRequest | None = None,
    ) -> str:
        self.template_names.append(template_name)
        return super().render(template_name, context, request)


@pytest.mark.parametrize(
    ("value", "expected_input"),
    [
        pytest.param(
            "test",
            '<input type="text" name="field" value="test" id="id_field">',
            id="value",
        ),
        pytest.param(
            None,
            '<input type="text" name="field" id="id_field">',
            id="none",
        ),
        pytest.param(
            "<b>",
            '<input type="text" name="field" value="&lt;b&gt;" id="id_field">',
            id="escaped",
        ),
    ],
)
def test_render(value: str | None, expected_input: str) -> None:
    output = ClearableInput().render("field", value, {"id": "id_field"})

    assertHTMLEqual(
        output,
        f'<div class="clear-holder">{expected_input}'
        '<button type="button" class="clear-helper" aria-label="Clear" hidden>'
        '<span aria-hidden="true">×</span></button></div>',  # noqa: RUF001
    )


def test_import_before_collectstatic(settings: Settings, tmp_path: Path) -> None:
    """With manifest storage and no manifest yet, even ``collectstatic`` must be able to start."""  # noqa: E501
    settings.DEBUG = False
    settings.STATIC_ROOT = tmp_path
    settings.STORAGES = {
        **settings.STORAGES,
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
        },
    }

    importlib.reload(widgets)


@pytest.mark.parametrize(
    ("debug", "suffix"),
    [
        pytest.param(True, "", id="debug"),
        pytest.param(False, ".min", id="production"),
    ],
)
def test_media_urls(settings: Settings, debug: bool, suffix: str) -> None:  # noqa: FBT001
    settings.DEBUG = debug

    media = f"{ClearableInput().media}"

    assert (
        f'<link href="/static/clearable_widget/css/clearable{suffix}.css" media="screen"'  # noqa: E501
        in media
    )
    assert f'<script src="/static/clearable_widget/js/clearable{suffix}.js">' in media


def test_media_urls_with_manifest_storage(settings: Settings, tmp_path: Path) -> None:
    settings.DEBUG = False
    settings.STATIC_ROOT = tmp_path
    settings.STORAGES = {
        **settings.STORAGES,
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
        },
    }
    call_command("collectstatic", interactive=False, verbosity=0)

    media = f"{ClearableInput().media}"

    assert re.search(
        r'href="/static/clearable_widget/css/clearable\.min\.[0-9a-f]{12}\.css" media="screen"',  # noqa: E501
        media,
    )
    assert re.search(
        r'src="/static/clearable_widget/js/clearable\.min\.[0-9a-f]{12}\.js"',
        media,
    )


def test_render_uses_given_renderer() -> None:
    renderer = RecordingRenderer()

    ClearableInput().render("field", "test", renderer=renderer)

    assert "clearable_widget/input.html" in renderer.template_names


def test_render_uses_project_template_override(
    settings: Settings,
    tmp_path: Path,
) -> None:
    template_path = tmp_path / "clearable_widget" / "input.html"
    template_path.parent.mkdir()
    template_path.write_text("{{ widget.name }}={{ widget.value }}")
    settings.TEMPLATES = [{**settings.TEMPLATES[0], "DIRS": [tmp_path]}]
    settings.FORM_RENDERER = "django.forms.renderers.TemplatesSetting"

    output = ClearableInput().render("field", "test")

    assert output == "field=test"
