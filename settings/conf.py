from decouple import config
from datetime import timedelta

# ---------------------------------------
# Environment variables
#

SECRET_KEY = config("BLOG_SECRET_KEY", cast=str)
ENV_ID = config("BLOG_ENV_ID", cast=str)
ADMIN_URL = config("BLOG_ADMIN_URL", cast=str)

# ---------------------------------------
# Django REST Framework settings
#
REST_FRAMEWORK = {
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=15),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=1),
    "SIGNING_KEY": SECRET_KEY,
    # "AUTH_HEADER_TYPES": ("JWT",),    # the word before the token. The default is "Bearer"
}


# -----------------------------------------
# Redis
#

REDIS_HOST = config("BLOG_REDIS_HOST", cast=str)
REDIS_PORT = config("BLOG_REDIS_PORT", cast=int)
REDIS_DB = config("BLOG_REDIS_DB", cast=int)



REDIS_URL = config("BLOG_REDIS_URL", cast=str)