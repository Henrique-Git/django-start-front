from http import HTTPStatus

import pytest
from base.models import StandardPage
from django.template.loader import get_template
from wagtail.models import Locale, Site


def test_standard_page_template_exists():
    template = get_template("base/standard_page.html")
    assert template is not None


def test_standard_page_template_renders_content(monkeypatch):
    monkeypatch.setattr(
        "wagtail.models.Page.get_full_url",
        lambda self, *args, **kwargs: "https://example.com/about-us/",
    )
    page = StandardPage(
        title="About us",
        content="<p>Welcome</p>",
        keywords="about, company",
    )
    rendered = get_template("base/standard_page.html").render({"page": page})

    assert "Welcome" in rendered
    assert 'class="standard-page"' in rendered
    assert 'content="about, company"' in rendered


def test_standard_page_template_renders_blank_content(monkeypatch):
    monkeypatch.setattr(
        "wagtail.models.Page.get_full_url",
        lambda self, *args, **kwargs: "https://example.com/empty-page/",
    )
    page = StandardPage(title="Empty page")
    rendered = get_template("base/standard_page.html").render({"page": page})

    assert 'class="standard-page"' in rendered
    assert "<main" in rendered


@pytest.fixture
def published_standard_page(root_page):
    Site.objects.create(
        hostname="testserver",
        port=80,
        root_page=root_page,
        is_default_site=True,
    )
    page = root_page.add_child(
        instance=StandardPage(
            title="About us",
            slug="about-us",
            content="<p>Welcome</p>",
            keywords="about",
        )
    )
    page.save_revision().publish()
    return page


@pytest.mark.django_db
def test_standard_page_is_served(client, published_standard_page):
    response = client.get("/about-us/")

    assert response.status_code == HTTPStatus.OK
    assert b"Welcome" in response.content
    assert b"standard-page" in response.content

    prefixed = client.get("/pt-br/about-us/")
    assert prefixed.status_code == HTTPStatus.NOT_FOUND


@pytest.mark.django_db
def test_standard_page_is_served_in_en(client, published_standard_page):
    locale, _created = Locale.objects.get_or_create(language_code="en")
    translation = published_standard_page.copy_for_translation(
        locale, copy_parents=True
    )
    translation.content = "<p>Welcome</p>"
    translation.save_revision().publish()

    response = client.get("/en/about-us/")

    assert response.status_code == HTTPStatus.OK
    assert b"Welcome" in response.content
    assert b"standard-page" in response.content
