# Support Panel Backend

Repository: https://git.zaraamad.ir/SinaSQP/zaraamad-support-panel-be.git

## Dynamic Database Connections with Django

This project demonstrates how to dynamically manage database connections for multiple cities using Django.

## Overview

Instead of hard-coding database connections for each city in `settings.py`, this project uses a `City` model to store connection details. The database connections are dynamically loaded when the application starts and when City records are modified.

## Features

- Store database connection details in a database table
- Dynamically update database connections when City records change
- Database router to route queries to the appropriate database
- Management commands to manage and verify city connections

## Setup

1. Install required dependencies:
   ```
   pip install django
   pip install djangorestframework
   ```

2. For PostgreSQL support:
   ```
   pip install psycopg2
   ```

3. For MySQL support:
   ```
   pip install mysqlclient
   ```

4. Run migrations:
   ```
   python manage.py migrate
   ```

5. Populate the City table with sample data:
   ```
   python manage.py populate_cities
   ```

## Management Commands

### populate_cities

Populates the City table with sample data:

```
python manage.py populate_cities
```

### list_cities

Lists all cities in the database:

```
python manage.py list_cities
```

### check_connections

Verifies database connections for all cities:

```
python manage.py check_connections
```

## How It Works

1. The `City` model stores connection details for each city's database.
2. The `db_utils.py` file contains functions to manage database connections:
   - `get_city_databases()`: Builds the `DATABASES` dictionary from all City records (eager loading).
   - `get_city_db_alias(city_id)`: Lazily injects a city's connection into `settings.DATABASES` the first time it's requested.
3. The `signals.py` file connects signals to update the database connections when City records change.
4. The `database_routers.py` file contains a router to route queries to the appropriate database.
5. The `apps.py` file ensures that signals are connected when the app is ready.

## Lazy Loading Approach

This project supports two approaches for managing database connections:

### 1. Eager Loading (Load All at Startup)

All city database connections are loaded when the application starts and when City records change. This is the default approach.

### 2. Lazy Loading (On-Demand)

City database connections are only added to `settings.DATABASES` when they are first requested. This is more efficient for applications with many cities where only a few are accessed at a time.

To use the lazy loading approach:

```python
from city_management.db_utils import get_city_db_alias

# Get the database alias for a city
alias = get_city_db_alias(city_id)

# Use the alias for database operations
from django.db import connections
cursor = connections[alias].cursor()

# Or use it with the ORM
from django.db.models import Q
from your_app.models import YourModel
results = YourModel.objects.using(alias).filter(Q(field=value))
```

When using the database router, you can provide the `city_id` in the hints:

```python
# The router will use get_city_db_alias to get the correct database
results = YourModel.objects.filter(field=value, **{'hints': {'city_id': city_id}})
```

## Adding a New City

To add a new city:

1. Use the Django admin interface to add a new City record.
2. Or use the Django shell:
   ```python
   from city_management.models import City
   City.objects.create(
       name="New City",
       db_engine="django.db.backends.postgresql",
       db_name="new_city_payments",
       db_user="newcity_user",
       db_password="secret",
       db_host="192.0.2.20",
       db_port="5432"
   )
   ```

The database connection will be automatically added to the `DATABASES` dictionary.
