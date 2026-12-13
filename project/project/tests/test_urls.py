import importlib

import pytest
from django.contrib.staticfiles import finders
from django.templatetags.static import static
from django.urls import clear_url_caches


def _reload_urls_with_debug(settings):
    settings.DEBUG = True
    import project.urls

    importlib.reload(project.urls)
    clear_url_caches()


def test_static_files():
    assert finders.find("index.css") is not None


def test_static_url():
    assert static("index.css") == "/static/index.css"


@pytest.mark.django_db
def test_static_urls(client, settings, tmp_path):
    settings.STATIC_ROOT = tmp_path / "static"
    _reload_urls_with_debug(settings)

    settings.STATIC_ROOT.mkdir(parents=True, exist_ok=True)
    (settings.STATIC_ROOT / "index.css").write_text("test", encoding="utf-8")

    response = client.get("/static/index.css")
    assert response.status_code == 200
    response.close()


@pytest.mark.django_db
def test_media_urls(client, settings, tmp_path):
    settings.MEDIA_ROOT = tmp_path / "media"
    _reload_urls_with_debug(settings)

    media_dir = settings.MEDIA_ROOT / "images"
    media_dir.mkdir(parents=True, exist_ok=True)
    (media_dir / "logo.png").write_bytes(b"fake")

    response = client.get("/media/images/logo.png")
    assert response.status_code == 200
    response.close()
