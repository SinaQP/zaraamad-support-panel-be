from django.apps import apps
from django.db import connections
from django.core.exceptions import ObjectDoesNotExist
from city_management.db_utils import get_city_db_alias
from city_management.error_utils import DatabaseConfigError, log_exception

class CityRouter:
    """
    A router to control database operations for city-specific databases.
    """
    def _get_db_for_city_model(self, model, operation, **hints):
        """
        Utility function to determine the database for city_data and subscriptions models.

        Args:
            model: The model class
            operation: The database operation (read or write)
            **hints: Additional hints including city_id

        Returns:
            str: The database alias to use, or None if not applicable
        """
        if hasattr(model, '_meta') and hasattr(model._meta, 'app_label') and (model._meta.app_label == 'city_data' or model._meta.app_label == 'subscriptions'):
            # Check if city_id is provided in hints
            city_id = hints.get('city_id')
            if city_id:
                # Use the get_city_db_alias function to get the correct database alias
                return get_city_db_alias(city_id)

            # If city_id is not provided, try to determine it from the instance
            instance = hints.get('instance')
            if instance and hasattr(instance, 'city_id'):
                return get_city_db_alias(instance.city_id)

            # Try to determine from the parent model if it's a related query
            parent_model = hints.get('model')
            if parent_model and hasattr(parent_model, '_meta') and hasattr(parent_model._meta, 'app_label') and (parent_model._meta.app_label == 'city_data' or parent_model._meta.app_label == 'subscriptions'):
                # Check if there's a parent instance with city_id
                parent_instance = hints.get('parent_instance')
                if parent_instance and hasattr(parent_instance, 'city_id'):
                    return get_city_db_alias(parent_instance.city_id)

            # If we still can't determine the city_id, log a warning
            error_msg = f"No city_id provided in hints for {model.__name__}"
            db_config_error = DatabaseConfigError(error_msg)
            log_exception(
                exc=db_config_error,
                context={'model': model.__name__, 'operation': operation, 'hints': str(hints)},
                level='warning'
            )
        return None

    def db_for_read(self, model, **hints):
        """
        Attempts to read city models go to their respective databases.

        Args:
            model: The model class
            **hints: Additional hints including city_id

        Returns:
            str: The database alias to use, or None if not applicable
        """
        return self._get_db_for_city_model(model, 'db_for_read', **hints)

    def db_for_write(self, model, **hints):
        """
        Attempts to write city models go to their respective databases.

        Args:
            model: The model class
            **hints: Additional hints including city_id

        Returns:
            str: The database alias to use, or None if not applicable
        """
        return self._get_db_for_city_model(model, 'db_for_write', **hints)

    def allow_relation(self, obj1, obj2, **hints):
        """
        Allow relations if both objects are in the same database.

        Args:
            obj1: The first object in the relation
            obj2: The second object in the relation
            **hints: Additional hints

        Returns:
            bool: True if the relation is allowed, None if the router has no opinion
        """
        if obj1._state.db == obj2._state.db:
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Prevent migrations from happening to city-specific databases except for subscriptions.
        Do not allow subscriptions to be migrated to the default database.

        Args:
            db: The database alias
            app_label: The application label
            model_name: The model name (optional)
            **hints: Additional hints

        Returns:
            bool: True if the migration is allowed, False if not allowed, None if the router has no opinion
        """
        # For the default database, only allow migrations for apps that are not city_data or subscriptions
        if db == 'default':
            return app_label != 'city_data' and app_label != 'subscriptions'

        # For any other database, let Django decide
        return None
