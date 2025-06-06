from django.test import TestCase
from django.apps import apps
from city_management.database_routers import CityRouter
from subscriptions.models import AppSubscription, SubscriptionMessage

class CityRouterTest(TestCase):
    """Test cases for the CityRouter."""

    def setUp(self):
        """Set up the test environment."""
        self.router = CityRouter()
        self.app_subscription_model = apps.get_model('subscriptions', 'AppSubscription')
        self.subscription_message_model = apps.get_model('subscriptions', 'SubscriptionMessage')

    def test_db_for_read_subscriptions(self):
        """Test that db_for_read returns None for subscription models without city_id hint."""
        # Without city_id hint, the router should return None
        self.assertIsNone(self.router.db_for_read(self.app_subscription_model))
        self.assertIsNone(self.router.db_for_read(self.subscription_message_model))

    def test_db_for_write_subscriptions(self):
        """Test that db_for_write returns None for subscription models without city_id hint."""
        # Without city_id hint, the router should return None
        self.assertIsNone(self.router.db_for_write(self.app_subscription_model))
        self.assertIsNone(self.router.db_for_write(self.subscription_message_model))

    def test_allow_migrate_subscriptions(self):
        """Test that allow_migrate returns False for subscription models in default database."""
        # Subscription models should not be migrated to the default database
        self.assertFalse(self.router.allow_migrate('default', 'subscriptions'))

        # Subscription models should be allowed to be migrated to city-specific databases
        self.assertIsNone(self.router.allow_migrate('city_1', 'subscriptions'))

    def test_allow_migrate_city_databases(self):
        """Test that migrations to city-specific databases are allowed."""
        # Migrations to city-specific databases should be allowed (router returns None)
        self.assertIsNone(self.router.allow_migrate('city_1', 'auth'))
        self.assertIsNone(self.router.allow_migrate('city_1', 'contenttypes'))
        self.assertIsNone(self.router.allow_migrate('city_1', 'sessions'))
        self.assertIsNone(self.router.allow_migrate('city_1', 'admin'))

    def test_allow_migrate_default_database(self):
        """Test that migrations for standard apps are allowed to the default database."""
        # Standard Django apps should be migrated to the default database
        self.assertTrue(self.router.allow_migrate('default', 'auth'))
        self.assertTrue(self.router.allow_migrate('default', 'contenttypes'))
        self.assertTrue(self.router.allow_migrate('default', 'sessions'))
        self.assertTrue(self.router.allow_migrate('default', 'admin'))
