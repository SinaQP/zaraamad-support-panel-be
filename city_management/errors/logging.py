"""
Error logging utilities for the city management app.

This module provides functions for logging errors and exceptions
in a consistent way across the codebase.
"""

import logging
import traceback

logger = logging.getLogger('city_management')

def log_exception(exc, context=None, level='error'):
    """
    Log an exception with appropriate level and context information.

    Args:
        exc: The exception to log
        context: Additional context information (optional)
        level: Logging level ('debug', 'info', 'warning', 'error', 'critical')
    """
    log_method = getattr(logger, level)

    # Format the error message
    error_message = f"Exception: {str(exc)}"
    if context:
        error_message += f" | Context: {context}"

    # Include stack trace for errors and critical issues
    if level in ('error', 'critical'):
        error_message += f"\n{traceback.format_exc()}"

    log_method(error_message)