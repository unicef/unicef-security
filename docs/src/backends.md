# Backends

The `unicef-security` app provides custom authentication backends.

## UNICEFAzureADTenantOAuth2Ext

An extension of `social_core.backends.azuread_tenant.AzureADTenantOAuth2` that adds support for UNICEF's Azure Active Directory tenant.

### Methods

- `user_data`: Decodes the ID token and returns the user data.

## SuperuserModelBackend

An extension of `django.contrib.auth.backends.ModelBackend` that restricts database (username/password) login to users who are both staff and superusers. Non-privileged users must authenticate through SSO instead.

## PermissionsBackend

An extension of `django.contrib.auth.backends.ModelBackend` that answers permission checks from users' groups and permissions, but never logs anyone in. Use it when Azure is the only way to log in: the Azure backends don't answer permission checks, so without it every user who is not a superuser has no permissions.

```python
AUTHENTICATION_BACKENDS = (
    "social_core.backends.azuread_tenant.AzureADTenantOAuth2",
    "unicef_security.backends.PermissionsBackend",
)
```

It does not make the password form appear on the admin login page.
