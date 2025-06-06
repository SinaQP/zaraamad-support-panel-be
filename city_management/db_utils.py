from city_management.errors.exceptions import DatabaseConfigError
from city_management.errors.logging import log_exception


def create_db_config_dict(config) -> dict:
    """
    Creates a database configuration dictionary from a CityDatabaseConfig object.

    Args:
        config (CityDatabaseConfig): The database configuration object

    Returns:
        dict: A dictionary with database configuration parameters
    """
    return {
        'ENGINE': 'mssql',
        'NAME': config.db_name,
        'USER': config.db_user,
        'PASSWORD': config.db_password,
        'HOST': config.db_host,
        'PORT': config.db_port,
        # ↓↓↓ All of these need to be present so Django’s wrappers don’t KeyError ↓↓↓
        'ATOMIC_REQUESTS': False,
        'AUTOCOMMIT': True,
        'CONN_MAX_AGE': 0,
        'CONN_HEALTH_CHECKS': False,
        # Use your project’s time zone or None if you want UTC:
        'TIME_ZONE': None,

        'OPTIONS': {
            'driver': 'ODBC Driver 17 for SQL Server',
        },
    }


def get_city_databases() -> dict:
    """
    Dynamically builds the DATABASES dictionary based on City model records.
    This function should be called after Django has initialized.

    Returns:
        dict: A dictionary of database configurations keyed by city alias

    Raises:
        DatabaseConnectionError: If there's an error connecting to the database
    """
    from django.apps import apps
    from django.conf import settings
    from city_management.error_utils import log_exception, DatabaseConnectionError, DatabaseConfigError, \
        CityNotFoundError

    # Use apps.get_model to avoid circular imports
    City = apps.get_model('city_management', 'City')
    CityDatabaseConfig = apps.get_model('city_management', 'CityDatabaseConfig')

    # Start with an empty dictionary (we'll keep the default database from settings)
    databases = {}

    # Add each city's database configuration
    try:
        # Get all cities with their database configurations
        for city in City.objects.all():
            try:
                # Get the database configuration for this city
                config = city.db_config
                # Use consistent city_id format for database aliases
                city_alias = f"city_{city.id}"
                databases[city_alias] = create_db_config_dict(config)

            except CityDatabaseConfig.DoesNotExist:
                # Skip cities without database configurations
                log_exception(
                    exc=f"City '{city.name}' has no database configuration",
                    context={'city_id': city.id, 'city_name': city.name},
                    level='warning'
                )
    except DatabaseConnectionError as e:
        # Handle specific database connection errors
        log_exception(
            exc=e,
            context={'operation': 'load_city_databases'},
            level='warning'
        )
    except Exception as e:
        # Handle the case when the City table doesn't exist yet (e.g., during migrations)
        # Convert generic exceptions to our custom exception type
        db_error = DatabaseConnectionError(f"Could not load city databases: {str(e)}")
        log_exception(
            exc=db_error,
            context={'operation': 'load_city_databases', 'original_exception': str(type(e))},
            level='warning'
        )

    return databases


def get_city_db_alias(city_id: int) -> str:
    """
    Given a City PK, return a unique alias string (e.g. 'city_42'),
    ensure that settings.DATABASES has an entry for it, and return that alias.

    This function lazily injects a city's connection into settings.DATABASES
    the first time it's requested.

    Args:
        city_id (int): The primary key of the City model

    Returns:
        str: The database alias for the city

    Raises:
        DatabaseConfigError: If the city has no database configuration
    """
    from django.conf import settings
    from django.db import connections
    from django.apps import apps

    # Use apps.get_model to avoid circular imports
    City = apps.get_model('city_management', 'City')
    CityDatabaseConfig = apps.get_model('city_management', 'CityDatabaseConfig')

    alias = f"city_{city_id}"

    # If we've already built settings.DATABASES[alias], skip re-adding:
    if alias not in settings.DATABASES:
        city = City.objects.get(pk=city_id)
        try:
            config = city.db_config
            settings.DATABASES[alias] = create_db_config_dict(config)
            print("Using DB engine for alias", alias, ":", config.db_engine)

            # Django will automatically set up the connection when it's first accessed
        except CityDatabaseConfig.DoesNotExist:
            # Handle the case when the city has no database configuration
            error_msg = f"City with ID {city_id} has no database configuration"
            db_config_error = DatabaseConfigError(error_msg)
            log_exception(
                exc=db_config_error,
                context={'city_id': city_id, 'operation': 'get_city_db_alias'},
                level='error'
            )
            raise db_config_error

    return alias
