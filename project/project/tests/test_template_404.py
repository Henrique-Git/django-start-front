from django.template import loader
from django.utils.translation import override
from pytest_django.asserts import assertInHTML


def test_base_template_exists_and_is_accessible():
    template = loader.get_template("404.html")
    assert template is not None


def test_base_template_render():
    template = loader.get_template("404.html")
    rendered = template.render()
    assert "html" in rendered.lower()


def test_404_template_title_in_portuguese():
    with override("pt-br"):
        template = loader.get_template("404.html")
        rendered = template.render()
        assertInHTML("<title>404 - Página não encontrada</title>", rendered)


def test_404_template_title_in_english():
    with override("en"):
        template = loader.get_template("404.html")
        rendered = template.render()
        assertInHTML("<title>404 - Page not found</title>", rendered)


def test_404_template_title_in_spanish():
    with override("es"):
        template = loader.get_template("404.html")
        rendered = template.render()
        assertInHTML("<title>404 - Página no encontrada</title>", rendered)


def test_404_template_header_in_portuguese():
    with override("pt-br"):
        template = loader.get_template("404.html")
        rendered = template.render()
        assertInHTML("<h1>404 - Página não encontrada</h1>", rendered)


def test_404_template_header_in_english():
    with override("en"):
        template = loader.get_template("404.html")
        rendered = template.render()
        assertInHTML("<h1>404 - Page not found</h1>", rendered)


def test_404_template_header_in_spanish():
    with override("es"):
        template = loader.get_template("404.html")
        rendered = template.render()
        assertInHTML("<h1>404 - Página no encontrada</h1>", rendered)


def test_404_template_content_in_portuguese():
    with override("pt-br"):
        template = loader.get_template("404.html")
        rendered = template.render()
        assertInHTML("<p>A página que você está procurando não existe.</p>", rendered)


def test_404_template_content_in_english():
    with override("en"):
        template = loader.get_template("404.html")
        rendered = template.render()
        assertInHTML("<p>The page you are looking for does not exist.</p>", rendered)


def test_404_template_content_in_spanish():
    with override("es"):
        template = loader.get_template("404.html")
        rendered = template.render()
        assertInHTML("<p>La página que busca no existe.</p>", rendered)
