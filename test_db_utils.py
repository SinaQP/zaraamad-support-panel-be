from django.conf import settings
import os
import sys

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'support_panel_be.settings.development')

import django
django.setup()

from city_management.db_utils import get_city_db_alias
from city_management.models import City

# Test the get_city_db_alias function
try:
    # Get the first city from the database
    city = City.objects.first()
    if city:
        print(f"Testing get_city_db_alias for city {city.id} ({city.name})")
        db_alias = get_city_db_alias(city.id)
        print(f"Database alias: {db_alias}")
        print("Test successful!")
    else:
        print("No cities found in the database.")
except Exception as e:
    print(f"Error: {str(e)}")
