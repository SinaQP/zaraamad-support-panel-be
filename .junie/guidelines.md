# Support Panel Backend Development Guidelines

This document provides essential information for developers working on the Support Panel Backend project.

## Build/Configuration Instructions

### Environment Setup

1. **Python Environment**:
   - The project requires Python 3.8+ and Django 5.2.2
   - Create a virtual environment:
     ```bash
     python -m venv .venv
     .venv\Scripts\activate  # On Windows
     source .venv/bin/activate  # On Unix/MacOS
     ```
   - Install dependencies:
     ```bash
     pip install -r requirements.txt
     ```

2. **Settings Configuration**:
   - The project uses multiple settings files for different environments:
     - `support_panel_be/settings/base.py`: Base settings shared across environments
     - `support_panel_be/settings/development.py`: Development-specific settings
     - `support_panel_be/settings/production.py`: Production-specific settings
   - When running commands, specify the settings module:
     ```bash
     python manage.py <command> --settings=support_panel_be.settings.development
     ```

3. **Database Configuration**:
   - The project uses SQLite by default for development
   - City-specific databases are loaded dynamically through the signal handler in `city_management.signals.py`
   - Database routing is handled by `city_management.database_routers.CityRouter`

4. **Running the Server**:
   ```bash
   python manage.py runserver --settings=support_panel_be.settings.development
   ```

## Testing Information

### Running Tests

1. **Running All Tests**:
   ```bash
   python manage.py test --settings=support_panel_be.settings.development
   ```

2. **Running Tests for a Specific App**:
   ```bash
   python manage.py test <app_name> --settings=support_panel_be.settings.development
   ```
   Example:
   ```bash
   python manage.py test subscriptions --settings=support_panel_be.settings.development
   ```

3. **Running a Specific Test Case or Method**:
   ```bash
   python manage.py test <app_name>.tests.<TestClass>.<test_method> --settings=support_panel_be.settings.development
   ```
   Example:
   ```bash
   python manage.py test subscriptions.tests.AppSubscriptionModelTest.test_end_date_validation --settings=support_panel_be.settings.development
   ```

### Writing Tests

1. **Test Structure**:
   - Tests should be placed in the `tests.py` file of each app or in a `tests` directory
   - Use Django's `TestCase` class for tests that require database access
   - Use `unittest.TestCase` for tests that don't require database access

2. **Example Test**:
   Here's an example test for the `AppSubscription` model:

   ```python
   from django.test import TestCase
   from django.utils import timezone
   from django.core.exceptions import ValidationError
   from datetime import timedelta
   from .models import AppSubscription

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
   ```

3. **Test Coverage**:
   - Aim to test all model methods, view logic, and edge cases
   - Use Django's test client for testing views and API endpoints
   - Mock external services and dependencies when necessary

## Additional Development Information

### Project Structure

- **Core Apps**:
  - `city_management`: Handles city-specific database connections and operations
  - `subscriptions`: Manages subscription status and messaging
  - `core`: Contains shared functionality and interfaces

### Code Style

- Follow PEP 8 guidelines for Python code
- Use Django's coding style for Django-specific code
- Document classes and methods with docstrings

### Error Handling

- The project uses custom error handling through `city_management.error_utils.exception_handler`
- Errors are logged to both console and file (see `LOGGING` configuration in settings)
- Use the provided error utilities for consistent error handling

### Database Routing

- The project uses a custom database router (`city_management.database_routers.CityRouter`)
- City-specific databases are loaded dynamically after Django initialization
- Be aware of this when writing code that interacts with multiple databases

### REST Framework

- The project uses Django REST Framework for API development
- API endpoints require authentication by default
- Pagination is enabled with a default page size of 10