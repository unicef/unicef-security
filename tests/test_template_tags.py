import pytest
from django.test import override_settings

from unicef_security.templatetags.security import ad_backend, has_model_backend, settings_value


@pytest.mark.parametrize(("key", "value"), [("LANGUAGE_CODE", "en-us"), ("AUTH_USER_MODEL", "demo.User")])
def test_settings_value(key, value):
    assert settings_value(key) == value


def test_ad_backend():
    assert ad_backend() == "/social/login/azuread-tenant-oauth2/"


def test_has_model_backend():
    assert has_model_backend() is True


@override_settings(AUTHENTICATION_BACKENDS=("social_core.backends.azuread_b2c.AzureADB2COAuth2",))
def test_has_model_backend_false():
    assert has_model_backend() is False


@override_settings(AUTHENTICATION_BACKENDS=("unicef_security.backends.PermissionsBackend",))
def test_has_model_backend_ignores_permissions_backend():
    assert has_model_backend() is False


@override_settings(AUTHENTICATION_BACKENDS=("django.contrib.auth.backends.ModelBackend",))
def test_has_model_backend_default():
    assert has_model_backend() is True
