from django.core.management.base import BaseCommand
from django.db import connections
from city_management.models import City
from city_management.db_utils import get_city_db_alias

class Command(BaseCommand):
    help = 'Checks database connections for all cities'

    def handle(self, *args, **options):
        cities = City.objects.all().order_by('name')
        
        if not cities:
            self.stdout.write(self.style.WARNING('No cities found in the database.'))
            return
        
        self.stdout.write(self.style.SUCCESS(f'Checking database connections for {cities.count()} cities:'))
        
        for city in cities:
            self.stdout.write(f'- {city.name}')
            
            try:
                # Get the database alias for this city
                alias = get_city_db_alias(city.id)
                
                # Try to get a cursor to test the connection
                with connections[alias].cursor() as cursor:
                    cursor.execute("SELECT 1")
                    result = cursor.fetchone()[0]
                    
                    if result == 1:
                        self.stdout.write(self.style.SUCCESS(f'  Connection successful: {alias}'))
                    else:
                        self.stdout.write(self.style.ERROR(f'  Connection test failed: {alias}'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'  Connection error: {str(e)}'))
        
        self.stdout.write(self.style.SUCCESS('Database connection check completed.'))