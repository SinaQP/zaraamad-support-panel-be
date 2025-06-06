"""
Centralized error handling utility for the Support Panel Backend.

This module re-exports the functions and classes from the errors module
to maintain backward compatibility.

The functionality has been reorganized into separate modules:
- city_management.errors.exceptions: Custom exception classes
- city_management.errors.logging: Error logging utilities
- city_management.errors.handlers: Error handling functions
"""

# Re-export exception classes
from city_management.errors.exceptions import (
    SupportPanelError,
    DatabaseConnectionError,
    DatabaseConfigError,
    CityNotFoundError,
    SubscriptionError,
    ValidationError,
    APIError,
)

# Re-export logging functions
from city_management.errors.logging import log_exception

# Re-export error handling functions
from city_management.errors.handlers import (
    handle_database_error,
    handle_validation_error,
    handle_not_found_error,
    exception_handler,
)