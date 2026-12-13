import pytest
from django.urls import NoReverseMatch, reverse


def test_admin_url():
    assert reverse("wagtailadmin_home") == "/admin/"
    with pytest.raises(NoReverseMatch):
        reverse("admin:index")
