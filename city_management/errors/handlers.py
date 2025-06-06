"""
Error handling functions for the city management app.

This module provides functions for handling different types of errors
in a consistent way across the codebase.
"""

from django.http import JsonResponse
from rest_framework import status
from rest_framework.views import exception_handler as drf_exception_handler
from city_management.errors.logging import log_exception

def handle_database_error(exc, context=None):
    """
    Handle database-related errors consistently.

    Args:
        exc: The database exception
        context: Additional context information (optional)

    Returns:
        dict: Error information for API responses
    """
    log_exception(exc, context, 'error')

    return {
        'error': 'Database Error',
        'detail': str(exc),
        'code': 'database_error'
    }

def handle_validation_error(exc, context=None):
    """
    Handle validation errors consistently.

    Args:
        exc: The validation exception
        context: Additional context information (optional)

    Returns:
        dict: Error information for API responses
    """
    log_exception(exc, context, 'warning')

    return {
        'error': 'Validation Error',
        'detail': str(exc),
        'code': 'validation_error'
    }

def handle_not_found_error(exc, context=None):
    """
    Handle not found errors consistently.

    Args:
        exc: The not found exception
        context: Additional context information (optional)

    Returns:
        dict: Error information for API responses
    """
    log_exception(exc, context, 'info')

    return {
        'error': 'Not Found',
        'detail': str(exc),
        'code': 'not_found'
    }

def exception_handler(exc, context):
    """
    Custom exception handler for DRF views.

    This function extends the default DRF exception handler to provide
    consistent error responses across the API.

    Args:
        exc: The raised exception
        context: The exception context

    Returns:
        Response: A DRF Response object
    """
    # Call DRF's default exception handler first
    response = drf_exception_handler(exc, context)

    # If DRF handled the exception, return its response
    if response is not None:
        return response

    # Log the unhandled exception
    log_exception(exc, context, 'error')

    # Return a generic error response
    data = {
        'error': 'Server Error',
        'detail': str(exc) if str(exc) else 'An unexpected error occurred',
        'code': 'server_error'
    }

    return JsonResponse(data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)