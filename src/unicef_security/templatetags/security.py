from django.conf import settings
from django.template import Library
from django.urls import reverse

register = Library()


@register.simple_tag()
def ad_backend():
    return reverse(
        "social:begin",
        args=[getattr(settings, "SOCIAL_AUTH_BACKEND_NAME", "azuread-tenant-oauth2")],
    )


@register.simple_tag
def settings_value(name):
    return getattr(settings, name, "")


@register.simple_tag
def has_model_backend():
    model_backends = (
        "django.contrib.auth.backends.ModelBackend",
        "unicef_security.backends.SuperuserModelBackend",
    )
    return any(backend in model_backends for backend in settings.AUTHENTICATION_BACKENDS)
