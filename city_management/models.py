from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import validate_ipv46_address
import re

class City(models.Model):
    """
    City model that stores basic city information.
    """
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = "City"
        verbose_name_plural = "Cities"

    def __str__(self):
        return self.name


class CityDatabaseConfig(models.Model):
    """
    Database configuration for a specific city.
    """
    city = models.OneToOneField(
        City, 
        on_delete=models.CASCADE, 
        related_name='db_config',
        primary_key=True
    )
    db_engine = models.CharField(
        max_length=100,
        default='django.db.backends.postgresql',
        help_text="Django DB ENGINE eg. 'django.db.backends.postgresql'"
    )
    db_name = models.CharField(max_length=255)
    db_user = models.CharField(max_length=150)
    db_password = models.CharField(max_length=150)
    db_host = models.CharField(max_length=255)
    db_port = models.CharField(max_length=6, default='5432')

    class Meta:
        verbose_name = "City Database Configuration"
        verbose_name_plural = "City Database Configurations"

    def clean(self):
        """
        Validate the database configuration parameters.
        """
        # Validate db_engine
        valid_engines = [
            'django.db.backends.postgresql',
            'django.db.backends.mysql',
            'django.db.backends.sqlite3',
            'django.db.backends.oracle',
        ]
        if self.db_engine not in valid_engines:
            raise ValidationError({
                'db_engine': f"Invalid database engine. Valid options are: {', '.join(valid_engines)}"
            })

        # Validate db_name
        if not self.db_name.strip():
            raise ValidationError({
                'db_name': "Database name cannot be empty"
            })

        # Validate db_host
        try:
            # Check if it's a valid IP address
            validate_ipv46_address(self.db_host)
        except ValidationError:
            # If not an IP, check if it's a valid hostname
            hostname_pattern = r'^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0-9\-]*[A-Za-z0-9])$'
            if not re.match(hostname_pattern, self.db_host) and self.db_host != 'localhost':
                raise ValidationError({
                    'db_host': "Invalid hostname or IP address"
                })

        # Validate db_port
        try:
            port = int(self.db_port)
            if port < 1 or port > 65535:
                raise ValidationError({
                    'db_port': "Port number must be between 1 and 65535"
                })
        except ValueError:
            raise ValidationError({
                'db_port': "Port must be a number"
            })

        super().clean()

    def __str__(self):
        return f"Database configuration for {self.city.name}"