from django.apps import AppConfig
from django.db.models.signals import post_migrate

class CityManagementConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'city_management'

    def ready(self):
        """
        Connect signals when the app is ready.
        """
        # Import and connect the signal handlers
        from city_management.signals import update_databases_on_migrate, update_databases_on_city_save, update_databases_on_city_delete

        # Connect the post_migrate signal
        post_migrate.connect(update_databases_on_migrate, sender=self)
