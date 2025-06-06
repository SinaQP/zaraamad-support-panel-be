from rest_framework import serializers
from .models import City, CityDatabaseConfig
from subscriptions.models import AppSubscription
from subscriptions.serializers import AppSubscriptionSerializer
from django.db import connections
from .db_utils import get_city_db_alias
from .error_utils import log_exception, APIError, DatabaseConnectionError, ValidationError, CityNotFoundError
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class CityDatabaseConfigSerializer(serializers.ModelSerializer):
    """
    Serializer for CityDatabaseConfig model.
    """

    class Meta:
        model = CityDatabaseConfig
        fields = ['city', 'db_engine', 'db_name', 'db_user', 'db_password', 'db_host', 'db_port']
        extra_kwargs = {
            'db_password': {'write_only': True}
        }


class CitySerializer(serializers.ModelSerializer):
    """
    Serializer for City model.
    """
    db_config = CityDatabaseConfigSerializer(read_only=True)

    class Meta:
        model = City
        fields = ['id', 'name', 'db_config']


class CityWithSubscriptionSerializer(serializers.ModelSerializer):
    """
    Serializer for City model that includes subscription status information.
    """
    subscription_status = serializers.SerializerMethodField()

    class Meta:
        model = City
        fields = ['id', 'name', 'subscription_status']

    def get_subscription_status(self, city):
        if not self._is_valid_city(city):
            self._log_invalid_city(city)
            return "invalid"

        return self._get_subscription_status_from_city_db(city)

    def _get_subscription_status_from_city_db(self, city):
        db_alias = get_city_db_alias(city.id)
        try:
            subscription = (
                AppSubscription.objects.using(db_alias)
                .filter(is_active=True, deleted_at__isnull=True)
                .order_by('-end_date')
                .first()
            )

            if not subscription:
                return "no-subscription"

            return subscription.get_status_message()
        except Exception as e:
            log_exception(
                exc=e,
                context={'city_id': city.id, 'db_alias': db_alias},
                level='warning'
            )
            return "unknown"

    def _is_valid_city(self, city):
        return city and hasattr(city, 'id') and bool(city.id)

    def _log_invalid_city(self, city):
        message = "Invalid city object"
        validation_error = ValidationError(message)
        log_exception(
            exc=validation_error,
            context={'city': str(city)},
            level='warning'
        )
