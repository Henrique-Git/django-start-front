from http import HTTPStatus

import pytest


@pytest.mark.django_db
def test_home_page(client):
    response = client.get("/")
    assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
def test_default_language_has_no_prefix(client):
    response = client.get("/pt-br/")
    assert response.status_code == HTTPStatus.NOT_FOUND
