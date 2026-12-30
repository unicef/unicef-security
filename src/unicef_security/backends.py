import os

from django.contrib.auth.backends import ModelBackend
import jwt
from social_core.backends.azuread_tenant import AzureADTenantOAuth2
from social_core.exceptions import AuthResponseError


class UNICEFAzureADTenantOAuth2Ext(AzureADTenantOAuth2):
    name = "unicef-azuread-tenant-oauth2"

    def user_data(self, access_token, *args, **kwargs):
        if "OAUTH2_VERIFY" in os.environ:
            verify = os.environ["OAUTH2_VERIFY"].lower() in ("true", "1", "yes")
        else:
            verify = True

        if verify:
            return super().user_data(access_token, *args, **kwargs)

        response = kwargs.get("response") or {}
        id_token = response.get("id_token") or access_token
        try:
            return jwt.decode(
                id_token,
                options={"verify_signature": False},
            )
        except jwt.PyJWTError as error:
            raise AuthResponseError(self, error)


class SuperuserModelBackend(ModelBackend):
    """Allow database (username/password) login only to users who are both staff and superusers."""

    def user_can_authenticate(self, user):
        return super().user_can_authenticate(user) and user.is_staff and user.is_superuser


class PermissionsBackend(ModelBackend):
    """Answer permission checks from users' groups and permissions, without letting anyone log in by password.

    The Azure backends know nothing about permissions. Without a backend that does, every user
    who is not a superuser has none.
    """

    def authenticate(self, request, username=None, password=None, **kwargs):
        return None

    # ModelBackend checks the password here on its own, without calling authenticate().
    async def aauthenticate(self, request, username=None, password=None, **kwargs):
        return None
