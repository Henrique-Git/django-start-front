import pytest


from django.template import Context, Template, loader

from django.test import RequestFactory, override_settings
from django.utils.translation import override
from pytest_django.asserts import assertInHTML
from wagtail.models import Page


def test_base_template_exists_and_is_accessible():
    template = loader.get_template("base.html")
    assert template is not None


def test_base_template_render():
    template = loader.get_template("base.html")
    rendered = template.render({})
    assert "html" in rendered.lower()


def test_base_template_is_extended():
    template = Template(
        "{% extends 'base.html' %}{% block title %}Test Title{% endblock %}"
    )
    rendered = template.render(Context({}))
    assert "Test Title" in rendered


# Metatags tests


def test_base_template_title_without_page():
    template = loader.get_template("base.html")
    rendered = template.render({"page": None})
    assertInHTML("<title>django-start-front</title>", rendered)


@pytest.mark.django_db
def test_base_template_title_with_page(monkeypatch):
    monkeypatch.setattr(
        "wagtail.models.Page.get_full_url",
        lambda self, *args, **kwargs: "https://example.com/page/",
    )
    page = Page.objects.create(title="Test Page", depth=1, path="1")
    template = loader.get_template("base.html")
    rendered = template.render({"page": page})
    assertInHTML("<title>Test Page | django-start-front</title>", rendered)


def test_base_template_meta_title_without_page():
    template = loader.get_template("base.html")
    rendered = template.render({"page": None})
    assertInHTML('<meta name="title" content="django-start-front" />', rendered)


@pytest.mark.django_db
def test_base_template_meta_title_with_page(monkeypatch):
    monkeypatch.setattr(
        "wagtail.models.Page.get_full_url",
        lambda self, *args, **kwargs: "https://example.com/page/",
    )
    page = Page.objects.create(title="Test Page", depth=1, path="1")
    template = loader.get_template("base.html")
    rendered = template.render({"page": page})
    assertInHTML(
        '<meta name="title" content="Test Page | django-start-front" />', rendered
    )


def test_base_template_meta_description_without_page():
    template = loader.get_template("base.html")
    rendered = template.render({"page": None})
    assertInHTML(
        '<meta name="description" content="Add your description here" />', rendered
    )


@pytest.mark.django_db
def test_base_template_meta_description_with_page(monkeypatch):
    monkeypatch.setattr(
        "wagtail.models.Page.get_full_url",
        lambda self, *args, **kwargs: "https://example.com/page/",
    )
    page = Page.objects.create(
        title="Test Page", depth=1, path="1", search_description="search description"
    )
    template = loader.get_template("base.html")
    rendered = template.render({"page": page})
    assertInHTML('<meta name="description" content="search description" />', rendered)


def test_base_template_canonical_without_page():
    template = loader.get_template("base.html")
    rendered = template.render({"page": None})
    assert '<link rel="canonical"' not in rendered


@pytest.mark.django_db
def test_base_template_canonical_with_page(monkeypatch):
    monkeypatch.setattr(
        "wagtail.models.Page.get_full_url",
        lambda self, *args, **kwargs: "https://example.com/page/",
    )
    page = Page.objects.create(title="Test Page", depth=1, path="1")
    template = loader.get_template("base.html")
    rendered = template.render({"page": page})
    assertInHTML('<link rel="canonical" href="https://example.com/page/" />', rendered)


def test_base_template_favicon():
    template = loader.get_template("base.html")
    rendered = template.render({"page": None})
    assertInHTML(
        '<link rel="icon" type="image/x-icon" href="/static/favicon.ico" />', rendered
    )


def test_base_template_og_title_without_page():
    template = loader.get_template("base.html")
    rendered = template.render({"page": None})
    assertInHTML('<meta property="og:title" content="django-start-front" />', rendered)


@pytest.mark.django_db
def test_base_template_og_title_with_page(monkeypatch):
    monkeypatch.setattr(
        "wagtail.models.Page.get_full_url",
        lambda self, *args, **kwargs: "https://example.com/page/",
    )
    page = Page.objects.create(title="Test Page", depth=1, path="1")
    template = loader.get_template("base.html")
    rendered = template.render({"page": page})
    assertInHTML(
        '<meta property="og:title" content="Test Page | django-start-front" />',
        rendered,
    )


def test_base_template_og_description_without_page():
    template = loader.get_template("base.html")
    rendered = template.render({"page": None})
    assertInHTML(
        '<meta property="og:description" content="Add your description here" />',
        rendered,
    )


@pytest.mark.django_db
def test_base_template_og_description_with_page(monkeypatch):
    monkeypatch.setattr(
        "wagtail.models.Page.get_full_url",
        lambda self, *args, **kwargs: "https://example.com/page/",
    )
    page = Page.objects.create(
        title="Test Page", depth=1, path="1", search_description="search description"
    )
    template = loader.get_template("base.html")
    rendered = template.render({"page": page})
    assertInHTML(
        '<meta property="og:description" content="search description" />', rendered
    )


@pytest.mark.parametrize(
    ("language", "og_locale"),
    [("pt-br", "pt_BR"), ("en", "en"), ("es", "es")],
)
def test_og_locale_follows_active_language(language, og_locale):
    template = loader.get_template("base.html")
    with override(language):
        rendered = template.render({"page": None})
    assertInHTML(
        f'<meta property="og:locale" content="{og_locale}" />',
        rendered,
    )


@pytest.mark.django_db
def test_base_template_og_url_with_page(monkeypatch):
    monkeypatch.setattr(
        "wagtail.models.Page.get_full_url",
        lambda self, *args, **kwargs: "https://example.com/page/",
    )
    page = Page.objects.create(title="Test Page", depth=1, path="1")
    template = loader.get_template("base.html")
    rendered = template.render({"page": page})
    assertInHTML(
        '<meta property="og:url" content="https://example.com/page/" />', rendered
    )


def test_base_template_og_image():
    request = RequestFactory().get("/")
    template = loader.get_template("base.html")
    rendered = template.render({"page": None, "request": request})
    assertInHTML(
        '<meta property="og:image" content="http://testserver/static/images/og-image.png" />',
        rendered,
    )


def test_base_template_og_image_https():
    request = RequestFactory().get("/", secure=True)
    template = loader.get_template("base.html")
    rendered = template.render({"page": None, "request": request})
    assertInHTML(
        '<meta property="og:image" content="https://testserver/static/images/og-image.png" />',
        rendered,
    )


@override_settings(STATIC_URL="static2/")
def test_base_template_og_image_different_static_url():
    request = RequestFactory().get("/")
    template = loader.get_template("base.html")
    rendered = template.render({"page": None, "request": request})
    assertInHTML(
        '<meta property="og:image" content="http://testserver/static2/images/og-image.png" />',
        rendered,
    )


@override_settings(ALLOWED_HOSTS=["www.example.com"])
def test_base_template_og_image_different_host():
    request = RequestFactory().get("/", HTTP_HOST="www.example.com")
    template = loader.get_template("base.html")
    rendered = template.render({"page": None, "request": request})
    assertInHTML(
        '<meta property="og:image" content="http://www.example.com/static/images/og-image.png" />',
        rendered,
    )
