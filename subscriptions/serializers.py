from rest_framework import serializers
from .models import AppSubscription, SubscriptionMessage

class SubscriptionMessageSerializer(serializers.ModelSerializer):
    """
    Serializer for SubscriptionMessage model.
    """
    class Meta:
        model = SubscriptionMessage
        fields = ['id', 'status', 'message_template']


class AppSubscriptionSerializer(serializers.ModelSerializer):
    """
    Serializer for AppSubscription model.
    """
    status_message = serializers.SerializerMethodField()

    class Meta:
        model = AppSubscription
        fields = ['id', 'start_date', 'end_date', 'grace_period_end_date', 'is_active', 'status_message']

    def get_status_message(self, obj):
        """
        Get the status message for the subscription.
        """
        return obj.get_status_message()