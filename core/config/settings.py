"""
Configuration settings loader for the support panel backend.

This module provides utilities for loading configuration settings
from environment variables with appropriate defaults and validation.
"""
import os
from typing import Any, Dict, Optional, Union, List, Callable

class ConfigurationError(Exception):
    """Exception raised for configuration errors."""
    pass

def get_env_variable(name: str, default: Any = None, required: bool = False,
                    validator: Optional[Callable[[Any], Any]] = None) -> Any:
    """
    Get a configuration value from an environment variable.

    Args:
        name: The name of the environment variable
        default: The default value to use if the environment variable is not set
        required: Whether the environment variable is required
        validator: A function to validate and/or convert the value

    Returns:
        The value of the environment variable, or the default value if not set

    Raises:
        ConfigurationError: If the environment variable is required but not set,
                           or if the value fails validation
    """
    value = os.environ.get(name)
    
    if value is None:
        if required:
            raise ConfigurationError(f"Required environment variable {name} is not set")
        return default
    
    if validator:
        try:
            return validator(value)
        except Exception as e:
            raise ConfigurationError(f"Invalid value for environment variable {name}: {str(e)}")
    
    return value

def get_bool(value: str) -> bool:
    """
    Convert a string value to a boolean.

    Args:
        value: The string value to convert

    Returns:
        The boolean value

    Raises:
        ValueError: If the value cannot be converted to a boolean
    """
    if value.lower() in ('true', 'yes', '1', 'y', 't'):
        return True
    if value.lower() in ('false', 'no', '0', 'n', 'f'):
        return False
    raise ValueError(f"Cannot convert {value} to boolean")

def get_int(value: str) -> int:
    """
    Convert a string value to an integer.

    Args:
        value: The string value to convert

    Returns:
        The integer value

    Raises:
        ValueError: If the value cannot be converted to an integer
    """
    return int(value)

def get_float(value: str) -> float:
    """
    Convert a string value to a float.

    Args:
        value: The string value to convert

    Returns:
        The float value

    Raises:
        ValueError: If the value cannot be converted to a float
    """
    return float(value)

def get_list(value: str, separator: str = ',') -> List[str]:
    """
    Convert a string value to a list.

    Args:
        value: The string value to convert
        separator: The separator to use for splitting the string

    Returns:
        The list value
    """
    return [item.strip() for item in value.split(separator) if item.strip()]

# Common configuration settings
DEBUG = get_env_variable('DEBUG', default='False', validator=get_bool)
SECRET_KEY = get_env_variable('SECRET_KEY', default='django-insecure-acix%13if&(-&jffcw^n-d!f)d5$813@mb=z6^c3g)#aqd=14%', required=DEBUG is False)
ALLOWED_HOSTS = get_env_variable('ALLOWED_HOSTS', default='localhost,127.0.0.1', validator=get_list)