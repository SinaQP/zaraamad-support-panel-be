from django.core.management.base import BaseCommand
from city_management.models import City, CityDatabaseConfig

class Command(BaseCommand):
    help = 'Populates the database with sample cities'

    def handle(self, *args, **options):
        # Sample city data
        cities = [
            {
                'name': 'Tehran',
                'db_config': {
                    'db_engine': 'django.db.backends.postgresql',
                    'db_name': 'tehran_payments',
                    'db_user': 'tehran_user',
                    'db_password': 'tehran_password',
                    'db_host': 'localhost',
                    'db_port': '5432',
                }
            },
            {
                'name': 'Mashhad',
                'db_config': {
                    'db_engine': 'django.db.backends.postgresql',
                    'db_name': 'mashhad_payments',
                    'db_user': 'mashhad_user',
                    'db_password': 'mashhad_password',
                    'db_host': 'localhost',
                    'db_port': '5432',
                }
            },
            {
                'name': 'Isfahan',
                'db_config': {
                    'db_engine': 'django.db.backends.postgresql',
                    'db_name': 'isfahan_payments',
                    'db_user': 'isfahan_user',
                    'db_password': 'isfahan_password',
                    'db_host': 'localhost',
                    'db_port': '5432',
                }
            },
        ]
        
        # Create cities and their database configurations
        for city_data in cities:
            city, created = City.objects.get_or_create(name=city_data['name'])
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created city: {city.name}'))
            else:
                self.stdout.write(f'City already exists: {city.name}')
            
            # Create or update database configuration
            db_config_data = city_data.get('db_config')
            if db_config_data:
                try:
                    db_config = city.db_config
                    # Update existing config
                    for key, value in db_config_data.items():
                        setattr(db_config, key, value)
                    db_config.save()
                    self.stdout.write(f'Updated database configuration for {city.name}')
                except CityDatabaseConfig.DoesNotExist:
                    # Create new config
                    db_config = CityDatabaseConfig(city=city, **db_config_data)
                    db_config.save()
                    self.stdout.write(self.style.SUCCESS(f'Created database configuration for {city.name}'))
        
        self.stdout.write(self.style.SUCCESS('Sample cities have been populated.'))