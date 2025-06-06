from django.conf import settings
from django.db import connections
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from city_management.error_utils import log_exception, DatabaseConnectionError

def update_databases_on_migrate(sender, **kwargs):
    """
    Update the DATABASES setting after migrations have been applied.
    This ensures that any new City records are reflected in the available database connections.
    """
    update_database_connections()

def update_database_connections():
    """
    Update the DATABASES setting with the latest City records.
    This function loads all city database connections at once.
    """
    try:
        # Import here to avoid circular imports
        from city_management.db_utils import get_city_databases

        # Update the DATABASES setting with the latest City records
        new_databases = get_city_databases()

        # Update the settings.DATABASES dictionary
        settings.DATABASES.update(new_databases)

        # Close existing connections to force new connections with updated settings
        connections.close_all()

        log_exception(
            exc="Database connections updated from City records.",
            context={'operation': 'update_database_connections'},
            level='info'
        )
    except DatabaseConnectionError as e:
        log_exception(
            exc=e,
            context={'operation': 'update_database_connections'},
            level='error'
        )
    except Exception as e:
        # Convert generic exceptions to our custom exception type
        db_error = DatabaseConnectionError(f"Error updating database connections: {str(e)}")
        log_exception(
            exc=db_error,
            context={'operation': 'update_database_connections', 'original_exception': str(type(e))},
            level='error'
        )

def remove_city_connection(city_id):
    """
    Remove a city's database connection from settings.DATABASES.
    This is used when a City record is deleted.
    """
    alias = f"city_{city_id}"
    if alias in settings.DATABASES:
        del settings.DATABASES[alias]
        # Close the connection to ensure it's not used anymore
        if alias in connections:
            connections[alias].close()
        log_exception(
            exc=f"Removed database connection for {alias}",
            context={'operation': 'remove_city_connection', 'city_id': city_id, 'alias': alias},
            level='info'
        )

@receiver(post_save, sender='city_management.City')
def update_databases_on_city_save(sender, instance, **kwargs):
    """
    Update the DATABASES setting when a City record is created or updated.
    This function uses both eager loading (updating all connections) and
    lazy loading (updating only if the connection already exists) approaches.
    """
    # Eager loading approach: update all connections
    update_database_connections()

    # Lazy loading approach: if this city's connection already exists, update it
    alias = f"city_{instance.pk}"
    if alias in settings.DATABASES:
        # Import here to avoid circular imports
        from city_management.db_utils import get_city_db_alias

        # This will update the connection if it already exists
        get_city_db_alias(instance.pk)

@receiver(post_delete, sender='city_management.City')
def update_databases_on_city_delete(sender, instance, **kwargs):
    """
    Update the DATABASES setting when a City record is deleted.
    This function uses both eager loading (updating all connections) and
    direct removal of the specific city's connection.
    """
    # Eager loading approach: update all connections
    update_database_connections()

    # Direct removal approach: remove this city's connection if it exists
    remove_city_connection(instance.pk)