from http import HTTPStatus

import pytest
from pytest_django.asserts import assertContains


@pytest.mark.django_db
def test_404_page(client):
    response = client.get("/non-existent-page/", follow=True)
    assert response.status_code == HTTPStatus.NOT_FOUND
    assertContains(
        response,
        "<title>404 - Página não encontrada</title>",
        status_code=HTTPStatus.NOT_FOUND,
        html=True,
    )


@pytest.mark.django_db
def test_404_page_in_english(client):
    response = client.get("/en/non-existent-page/", follow=True)
    assert response.status_code == HTTPStatus.NOT_FOUND
    assertContains(
        response,
        "<title>404 - Page not found</title>",
        status_code=HTTPStatus.NOT_FOUND,
        html=True,
    )
