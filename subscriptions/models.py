import jdatetime
from django.db import models
from django_jalali.db import models as jmodels
from django.utils import timezone

class SubscriptionMessage(models.Model):
    STATUS_CHOICES = [
        ('expired', 'Expired'),
        ('grace', 'Grace Period'),
        ('near_expiry', 'Near Expiry'),
    ]

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, unique=True)
    message_template = models.TextField(
        help_text="Use {days} for remaining days."
    )

    def __str__(self):
        return f"Message for {self.get_status_display()}"

    class Meta:
        db_table = 'Sub].[SubscriptionMessage'

class AppSubscription(models.Model):
    start_date = jmodels.jDateTimeField(auto_now_add=True)
    end_date = jmodels.jDateTimeField()
    grace_period_end_date = jmodels.jDateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    deleted_at = jmodels.jDateTimeField(null=True, blank=True)

    def get_status_message(self):
        if not self.start_date or not self.end_date:
            return ''
        from datetime import timezone, timedelta
        import jdatetime

        tehran_tz = timezone(timedelta(hours=3, minutes=30))
        now_jalali = jdatetime.datetime.now(tehran_tz)
        days_until_expiry = (self.end_date - now_jalali).days
        if days_until_expiry <= 0:
            if self.grace_period_end_date:
                grace_days = (self.grace_period_end_date - now_jalali).days
                if grace_days > 0:
                    print('HERE1')
                    return self.render_template('grace', grace_days)
            print('HERE2',self.render_template('expired'))
            return self.render_template('expired')

        if days_until_expiry <= 10:
            print('HERE3')
            return self.render_template('near_expiry', days_until_expiry)

        return ''

    def render_template(self, status_key, days=0):
        try:
            db_alias = self._state.db
            template = SubscriptionMessage.objects.using(db_alias).get(status=status_key).message_template
            return template.format(days=days) if days is not None else template
        except SubscriptionMessage.DoesNotExist:
            return ''
        except Exception:
            return ''

    def __str__(self):
        return f"App Subscription (Active: {self.is_active})"

    class Meta:
        db_table = 'Sub].[Subscription'

