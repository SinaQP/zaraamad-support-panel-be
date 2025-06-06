from django.test import TestCase
from django.utils import timezone
from django.core.exceptions import ValidationError
from datetime import timedelta
from .models import AppSubscription, SubscriptionMessage


class AppSubscriptionModelTest(TestCase):
    """Test cases for the AppSubscription model."""

    def test_end_date_validation(self):
        """Test that ValidationError is raised when end_date is before start_date."""
        # Create a subscription with end_date before start_date
        start_date = timezone.now()
        end_date = start_date - timedelta(days=1)  # End date is 1 day before start date

        subscription = AppSubscription(
            start_date=start_date,
            end_date=end_date
        )

        # Verify that validation raises an error
        with self.assertRaises(ValidationError):
            subscription.clean()

    def test_grace_period_validation(self):
        """Test that ValidationError is raised when grace_period_end_date is before end_date."""
        start_date = timezone.now()
        end_date = start_date + timedelta(days=30)  # End date is 30 days after start date
        grace_period_end_date = end_date - timedelta(days=1)  # Grace period end date is before end date

        subscription = AppSubscription(
            start_date=start_date,
            end_date=end_date,
            grace_period_end_date=grace_period_end_date
        )

        # Verify that validation raises an error
        with self.assertRaises(ValidationError):
            subscription.clean()


class SubscriptionMessageModelTest(TestCase):
    """Test cases for the SubscriptionMessage model."""

    def test_subscription_message_str(self):
        """Test the string representation of a SubscriptionMessage."""
        message = SubscriptionMessage(
            status='expired',
            message_template='Your subscription has expired.'
        )
        self.assertEqual(str(message), "Expired Message")
