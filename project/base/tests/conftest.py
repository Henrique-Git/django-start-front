import pytest
from wagtail.models import Page


@pytest.fixture
def root_page(db):
    return Page.get_first_root_node()
