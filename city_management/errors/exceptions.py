"""
Custom exception classes for the city management app.

This module defines custom exception classes for various error scenarios
in the city management app, providing more specific error types than generic exceptions.
"""

class SupportPanelError(Exception):
    """Base exception class for all Support Panel errors."""
    pass

class DatabaseConnectionError(SupportPanelError):
    """Exception raised for errors related to database connections."""
    pass

class DatabaseConfigError(SupportPanelError):
    """Exception raised for errors related to database configuration."""
    pass

class CityNotFoundError(SupportPanelError):
    """Exception raised when a city is not found."""
    pass

class SubscriptionError(SupportPanelError):
    """Exception raised for errors related to subscriptions."""
    pass

class ValidationError(SupportPanelError):
    """Exception raised for validation errors."""
    pass

class APIError(SupportPanelError):
    """Exception raised for API-related errors."""
    pass