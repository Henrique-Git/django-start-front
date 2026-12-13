import pytest
from base.models import StandardPage
from django.core.exceptions import ValidationError
from django.utils.translation import override


@pytest.mark.django_db
def test_standard_page_can_be_created_with_custom_fields(root_page):
    page = root_page.add_child(
        instance=StandardPage(
            title="About us",
            slug="about-us",
            content="<p>Welcome</p>",
            keywords="about, company",
        )
    )

    saved = StandardPage.objects.get(pk=page.pk)
    assert saved.title == "About us"
    assert saved.content == "<p>Welcome</p>"
    assert saved.keywords == "about, company"


@pytest.mark.django_db
def test_standard_page_allows_blank_custom_fields(root_page):
    page = root_page.add_child(
        instance=StandardPage(title="Empty page", slug="empty-page")
    )

    assert page.content == ""
    assert page.keywords == ""


@pytest.mark.django_db
def test_keywords_rejects_values_over_256_characters():
    page = StandardPage(title="Test", keywords="x" * 257)

    with pytest.raises(ValidationError):
        page.full_clean()


@pytest.mark.django_db
def test_specific_returns_standard_page_instance(root_page):
    page = root_page.add_child(instance=StandardPage(title="Test", slug="test"))

    assert page.specific_class is StandardPage
    assert isinstance(page.specific, StandardPage)


def test_meta_verbose_names_in_portuguese():
    with override("pt-BR"):
        assert StandardPage._meta.verbose_name == "página padrão"
        assert StandardPage._meta.verbose_name_plural == "páginas padrão"


def test_meta_verbose_names_in_spanish():
    with override("es"):
        assert StandardPage._meta.verbose_name == "página estándar"
        assert StandardPage._meta.verbose_name_plural == "páginas estándar"


def test_meta_verbose_names_in_english():
    with override("en"):
        assert StandardPage._meta.verbose_name == "standard page"
        assert StandardPage._meta.verbose_name_plural == "standard pages"


def test_field_verbose_names_in_portuguese():
    with override("pt-BR"):
        assert StandardPage._meta.get_field("content").verbose_name == "conteúdo"
        assert StandardPage._meta.get_field("keywords").verbose_name == "palavras-chave"


def test_field_verbose_names_in_spanish():
    with override("es"):
        assert StandardPage._meta.get_field("content").verbose_name == "contenido"
        assert StandardPage._meta.get_field("keywords").verbose_name == "palabras clave"


def test_field_verbose_names_in_english():
    with override("en"):
        assert StandardPage._meta.get_field("content").verbose_name == "content"
        assert StandardPage._meta.get_field("keywords").verbose_name == "keywords"


def test_content_panels_include_content():
    panel_fields = {
        panel.field_name
        for panel in StandardPage.content_panels
        if hasattr(panel, "field_name")
    }
    assert "content" in panel_fields


def test_promote_panels_include_keywords():
    panel_fields = {
        panel.field_name
        for panel in StandardPage.promote_panels
        if hasattr(panel, "field_name")
    }
    assert "keywords" in panel_fields


def test_search_fields_include_custom_fields():
    search_field_names = {
        field.field_name
        for field in StandardPage.search_fields
        if hasattr(field, "field_name")
    }
    assert search_field_names >= {"content", "keywords"}
