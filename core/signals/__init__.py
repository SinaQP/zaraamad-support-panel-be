"""
Signals for cross-app communication.

This module defines signals that can be used for communication between apps,
reducing direct dependencies between them.
"""

from django.dispatch import Signal

# Database-related signals
database_config_changed = Signal()  # Sent when a database configuration is changed
database_connection_created = Signal()  # Sent when a database connection is created
database_connection_closed = Signal()  # Sent when a database connection is closed

# City-related signals
city_created = Signal()  # Sent when a city is created
city_updated = Signal()  # Sent when a city is updated
city_deleted = Signal()  # Sent when a city is deleted

# Subscription-related signals
subscription_created = Signal()  # Sent when a subscription is created
subscription_updated = Signal()  # Sent when a subscription is updated
subscription_expired = Signal()  # Sent when a subscription expires
subscription_deleted = Signal()  # Sent when a subscription is deleted