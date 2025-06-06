"""
Development settings for the support panel backend.

This module contains settings that are specific to the development environment.
"""

from support_panel_be.settings.base import *
from core.config.settings import get_env_variable, get_bool

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = get_env_variable('DEBUG', default='True', validator=get_bool)

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = get_env_variable('SECRET_KEY', default='django-insecure-acix%13if&(-&jffcw^n-d!f)d5$813@mb=z6^c3g)#aqd=14%')

# Allow all hosts in development
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# CORS settings
CORS_ALLOW_ALL_ORIGINS = True

# Email settings
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Logging
for logger in LOGGING['loggers']:
    LOGGING['loggers'][logger]['level'] = 'DEBUG'

# Suppress Django's file monitoring debug messages
LOGGING['loggers']['django.utils.autoreload'] = {
    'handlers': ['file'],
    'level': 'INFO',
    'propagate': False,
}
