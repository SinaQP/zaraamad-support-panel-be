from django.core.management.base import BaseCommand
from city_management.models import City, CityDatabaseConfig

class Command(BaseCommand):
    help = 'Lists all cities in the database'

    def handle(self, *args, **options):
        cities = City.objects.all().order_by('name')
        
        if not cities:
            self.stdout.write(self.style.WARNING('No cities found in the database.'))
            return
        
        self.stdout.write(self.style.SUCCESS(f'Found {cities.count()} cities:'))
        
        for city in cities:
            self.stdout.write(f'- {city.name}')
            
            try:
                config = city.db_config
                self.stdout.write(f'  Database: {config.db_name} on {config.db_host}:{config.db_port}')
            except CityDatabaseConfig.DoesNotExist:
                self.stdout.write(self.style.WARNING(f'  No database configuration for {city.name}'))