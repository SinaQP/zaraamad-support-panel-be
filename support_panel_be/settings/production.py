"""
Production settings for the support panel backend.

This module contains settings that are specific to the production environment.
"""

from support_panel_be.settings.base import *
from core.config.settings import get_env_variable, get_bool, get_int

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = False

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = get_env_variable('SECRET_KEY')

# Security settings
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_HSTS_SECONDS = get_env_variable('SECURE_HSTS_SECONDS', default='31536000', validator=get_int)
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Allowed hosts
ALLOWED_HOSTS = get_env_variable('ALLOWED_HOSTS', default='').split(',')

# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases
DATABASES = {
    'default': {
        'ENGINE': get_env_variable('DB_ENGINE', default='django.db.backends.postgresql'),
        'NAME': get_env_variable('DB_NAME'),
        'USER': get_env_variable('DB_USER'),
        'PASSWORD': get_env_variable('DB_PASSWORD'),
        'HOST': get_env_variable('DB_HOST'),
        'PORT': get_env_variable('DB_PORT', default='5432'),
        'CONN_MAX_AGE': get_env_variable('DB_CONN_MAX_AGE', default='60', validator=get_int),
    }
}

# CORS settings
CORS_ALLOWED_ORIGINS = get_env_variable('CORS_ALLOWED_ORIGINS', default='').split(',')

# Email settings
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = get_env_variable('EMAIL_HOST')
EMAIL_PORT = get_env_variable('EMAIL_PORT', default='587', validator=get_int)
EMAIL_HOST_USER = get_env_variable('EMAIL_HOST_USER')
EMAIL_HOST_PASSWORD = get_env_variable('EMAIL_HOST_PASSWORD')
EMAIL_USE_TLS = get_env_variable('EMAIL_USE_TLS', default='True', validator=get_bool)
DEFAULT_FROM_EMAIL = get_env_variable('DEFAULT_FROM_EMAIL')

# Logging
LOGGING['handlers']['file']['level'] = 'INFO'