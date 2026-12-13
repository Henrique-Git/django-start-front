from base.apps import BaseConfig
from django.apps import apps
from django.conf import settings


def test_base_app_is_installed():
    assert "base" in settings.INSTALLED_APPS


def test_wagtail_apps_precede_django_admin():
    installed = settings.INSTALLED_APPS
    assert installed.index("wagtail.admin") < installed.index("django.contrib.admin")


def test_base_app_config_is_registered():
    app_config = apps.get_app_config("base")

    assert isinstance(app_config, BaseConfig)
    assert app_config.name == "base"
    assert app_config.label == "base"
