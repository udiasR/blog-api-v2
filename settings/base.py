import os

from settings.conf import *
from django.urls import reverse_lazy
from django.templatetags.static import static
from django.utils.translation import gettext_lazy as _


#---------------------------------------------------
# Path
#

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT_URLCONF = 'settings.urls'
WSGI_APPLICATION = 'settings.wsgi.application'
ASGI_APPLICATION = 'settings.asgi.application'
AUTH_USER_MODEL = 'auths.CustomUser'

#---------------------------------------------------
# Apps
#

DJANGO_AND_THIRD_PARTY_APPS = [
    'unfold',
    'unfold.contrib.filters',
    'unfold.contrib.forms',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
]


PROJECT_APPS  = [
    'apps.blog.apps.BlogConfig',
    'apps.auths.apps.AuthsConfig',
]


INSTALLED_APPS = DJANGO_AND_THIRD_PARTY_APPS + PROJECT_APPS


#---------------------------------------------------
# Middleware | Templates | Validators | Cache
#


MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": REDIS_URL,
        "OPTIONS": {
            "CLIENT_CLASS": "django_redis.client.DefaultClient",
        },
    }
}

#---------------------------------------------------
# Internationalization
#

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True

#---------------------------------------------------
# Static | Media
#

STATIC_URL = 'static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

#---------------------------------------------------
# Celery
#

CELERY_BROKER_URL = REDIS_URL
CELERY_RESULT_BACKEND = CELERY_BROKER_URL
CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TASK_SERIALIZER = "json"
CELERY_RESULT_SERIALIZER = "json"
CELERY_TIMEZONE = TIME_ZONE





#---------------------------------------------------
# Unfold
#


# UNFOLD = {
#     "SITE_TITLE": "Blog API",
#     "SITE_HEADER": "Blog API",
#     "SITE_SUBHEADER": "Appears under SITE_HEADER",
#     "SITE_VERSION": "0.1.0",
#     "SITE_DROPDOWN": [
#         {
#             "icon": "diamond",
#             "title": "Github repository",
#             "link": "https://github.com/udiasR/blog-api-v2",
#         },
#         {
#             "icon": "variable_insert",
#             "title": "Unfold docs",
#             "link": "https://unfoldadmin.com/docs/",
#         },
#     ],
#     "COMMAND": {
#         "search_models": True,  # Default: False
#         "search_callback": "utils.search_callback",
#         "show_history": True,  # Enable history
#     },
#     "SITE_URL": "/",
#     "SITE_VIEWS": [
#         ("some-path-to-view", "name_of_view_1", "path.to.view_itself_1"),
#         ("other-path-to-view", "another_name_of_view_2", "path.to.view_itself_2"),
#     ],
#     # "SITE_ICON": lambda request: static("icon.svg"),  # both modes, optimise for 32px height
#     "SITE_ICON": {
#         "light": lambda request: static("icon-light.svg"),  # light mode
#         "dark": lambda request: static("icon-dark.svg"),  # dark mode
#     },
#     # "SITE_LOGO": lambda request: static("logo.svg"),  # both modes, optimise for 32px height
#     "SITE_LOGO": {
#         "light": lambda request: static("logo-light.svg"),  # light mode
#         "dark": lambda request: static("logo-dark.svg"),  # dark mode
#     },
#     "SITE_SYMBOL": "speed",  # symbol from icon set
#     "SITE_FAVICONS": [
#         {
#             "rel": "icon",
#             "sizes": "32x32",
#             "type": "image/svg+xml",
#             "href": lambda request: static("favicon.svg"),
#         },
#     ],
#     "SHOW_HISTORY": True,  # show/hide "History" button, default: True
#     "SHOW_VIEW_ON_SITE": True,  # show/hide "View on site" button, default: True
#     "SHOW_BACK_BUTTON": False,  # show/hide "Back" button on changeform in header, default: False
#     "SHOW_UI_WARNINGS": False,  # show/hide warnings in UI, default: False
#     "ENVIRONMENT": "sample_app.environment_callback",  # environment name in header
#     "ENVIRONMENT_TITLE_PREFIX": "sample_app.environment_title_prefix_callback",  # environment name prefix in title tag
#     "DASHBOARD_CALLBACK": "sample_app.dashboard_callback",
#     "THEME": "dark",  # Force theme: "dark" or "light". Will disable theme switcher
#     "LOGIN": {
#         "image": lambda request: static("sample/login-bg.jpg"),
#         "redirect_after": lambda request: reverse_lazy("admin:APP_MODEL_changelist"),
#         # Inherits from `unfold.forms.AuthenticationForm`
#         # "form": "app.forms.CustomLoginForm",
#     },
#     "STYLES": [
#         lambda request: static("css/style.css"),
#     ],
#     "SCRIPTS": [
#         lambda request: static("js/script.js"),
#     ],
#     "BORDER_RADIUS": "6px",
#     "COLORS": {
#         "base": {
#             "50": "oklch(98.5% .002 247.839)",
#             "100": "oklch(96.7% .003 264.542)",
#             "200": "oklch(92.8% .006 264.531)",
#             "300": "oklch(87.2% .01 258.338)",
#             "400": "oklch(70.7% .022 261.325)",
#             "500": "oklch(55.1% .027 264.364)",
#             "600": "oklch(44.6% .03 256.802)",
#             "700": "oklch(37.3% .034 259.733)",
#             "800": "oklch(27.8% .033 256.848)",
#             "900": "oklch(21% .034 264.665)",
#             "950": "oklch(13% .028 261.692)",
#         },
#         "primary": {
#             "50": "oklch(97.7% .014 308.299)",
#             "100": "oklch(94.6% .033 307.174)",
#             "200": "oklch(90.2% .063 306.703)",
#             "300": "oklch(82.7% .119 306.383)",
#             "400": "oklch(71.4% .203 305.504)",
#             "500": "oklch(62.7% .265 303.9)",
#             "600": "oklch(55.8% .288 302.321)",
#             "700": "oklch(49.6% .265 301.924)",
#             "800": "oklch(43.8% .218 303.724)",
#             "900": "oklch(38.1% .176 304.987)",
#             "950": "oklch(29.1% .149 302.717)",
#         },
#         "font": {
#             "subtle-light": "var(--color-base-500)",  # text-base-500
#             "subtle-dark": "var(--color-base-400)",  # text-base-400
#             "default-light": "var(--color-base-600)",  # text-base-600
#             "default-dark": "var(--color-base-300)",  # text-base-300
#             "important-light": "var(--color-base-900)",  # text-base-900
#             "important-dark": "var(--color-base-100)",  # text-base-100
#         },
#     },
#     "SIDEBAR": {
#         "show_search": False,  # Search in applications and models names
#         "show_all_applications": False,  # Dropdown with all applications and models
#         "navigation": [
#             {
#                 "title": _("Navigation"),
#                 "separator": True,  # Top border
#                 "collapsible": True,  # Collapsible group of links
#                 "items": [
#                     {
#                         "title": _("Dashboard"),
#                         "icon": "dashboard",  # Supported icon set: https://fonts.google.com/icons
#                         "icon_template": "helpers/icon/dashboard.svg",
#                         "link": reverse_lazy("admin:index"),
#                         "link_attrs": {
#                             "title": "Example title",
#                             "target": "_blank",
#                         },
#                         "badge": "sample_app.badge_callback",
#                         "badge_variant": "info",  # info, success, warning, primary, danger
#                         "badge_style": "solid",  # background fill style
#                         "badge_class": "ml-auto",  # additional class for badge
#                         "permission": lambda request: request.user.is_superuser,
#                     },
#                     {
#                         "title": _("Users"),
#                         "icon": "people",
#                         "link": reverse_lazy("admin:auth_user_changelist"),
#                     },
#                 ],
#             },
#         ],
#     },      
#     "TABS": [
#         {
#             "models": [
#                 "blog.post",
#             ],
#             "items": [
#                 {
#                     "title": "All",
#                     "link": reverse_lazy("admin:blog_post_changelist"),
#                     "permission": "sample_app.permission_callback",
#                 },
#                 {
#                     "title": "Published",
#                     "link": "apps.blog.callbacks.published_tab_link",
#                 },
#                 {
#                     "title": "Drafts",
#                     "link": "apps.blog.callbacks.drafts_tab_link",
#                 },

#             ],
#         },
#     ],
# }
