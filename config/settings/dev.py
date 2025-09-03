from datetime import timedelta
import json
from dotenv import load_dotenv
from .base import *
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv()

DEBUG = True
ALLOWED_HOSTS = json.loads(os.getenv("ALLOWED_HOSTS", '["127.0.0.1"]'))

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "rest_framework_simplejwt",
    "corsheaders",
    "apps.users",
    # "apps.core",
]
AUTH_USER_MODEL = "users.User"

SECRET_KEY = os.getenv("SECRET_KEY")
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",  # Must be BEFORE Authentication
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
WSGI_APPLICATION = "config.wsgi.application"

# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv(
            "DB_NAME",
        ),
        "USER": os.getenv("DB_USER", ""),
        "PASSWORD": os.getenv("DB_USER_PASSWORD", "7788"),
        "HOST": os.getenv("DB_HOST", "172.27.165.159"),
        "PORT": os.getenv("DB_PORT", "5432"),
    }
}

# GOOGLE_CLIENT_ID = os.environ.get(
#     "GOOGLE_CLIENT_ID",
#     "68741015514-36ta4iljsovtenp1nao3gcmhg6g2lo72.apps.googleusercontent.com",
# )
# GOOGLE_CLIENT_SECRET = os.environ.get(
#     "GOOGLE_CLIENT_SECRET", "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"
# )
# GOOGLE_REDIRECT_URI = (
#     "http://127.0.0.1:8080/api/core/google-meet/redirect/"  # Adjust this for production
# )

# ZOOM_CLIENT_ID = os.environ.get("ZOOM_CLIENT_ID", "alpgVoeSLuRm8uidPbbA")
# ZOOM_CLIENT_SECRET = os.environ.get(
#     "ZOOM_CLIENT_SECRET", "DMdhYI56yNL3cIYs9Owu1oQUkvkjuA1c"
# )
# ZOOM_REDIRECT_URI = "http://127.0.0.1:8080/api/core/zoom/redirect/"

# GOOGLE_SCOPES = (os.environ.get("GOOGLE_SCOPES") or "").split()

# celery
# CELERY_BROKER_URL = "redis://172.27.165.159:6379/0"
# CELERY_RESULT_BACKEND = "redis://172.27.165.159:6379/0"

# from celery.schedules import crontab

# CELERY_BEAT_SCHEDULE = {
#     "sync-google-calendar-for-all-users": {
#         "task": "apps.core.tasks.sync_all_users_google_calendar",
#         "schedule": crontab(minute="*/1"),  # every 5 minutes
#     },
# }


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 10,  # default page size
}


SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=1),  # default is 5 minutes
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),  # default is 1 day
    "ROTATE_REFRESH_TOKENS": False,
    "BLACKLIST_AFTER_ROTATION": True,
}


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = "en-us"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = "static/"

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
