# Support Panel API Documentation

This document provides information about the API endpoints available in the Support Panel Backend.

## Base URL

All API endpoints are prefixed with `/api/`.

## Authentication

Authentication details are not specified in the current implementation.

## API Endpoints

### City Management

Base path: `/api/city_management/`

#### Users

- **Endpoint**: `/api/city_management/users/`
- **Methods**: GET
- **Description**: Read-only access to user data
- **Response Fields**:
  - `id`: User ID
  - `username`: Username
  - `email`: User email

#### Cities

- **Endpoint**: `/api/city_management/cities/`
- **Methods**: GET, POST, PUT, PATCH, DELETE
- **Description**: Full CRUD operations for cities
- **Request/Response Fields**:
  - `id`: City ID
  - `name`: City name
  - `db_config`: Database configuration (read-only)

#### Cities with Subscription

- **Endpoint**: `/api/city_management/cities-with-subscription/`
- **Methods**: GET
- **Description**: Read-only access to cities with their subscription status
- **Response Fields**:
  - `id`: City ID
  - `name`: City name
  - `subscription_status`: Object containing subscription status information
    - `status`: Status of the subscription (active, grace, expired, near_expiry, error, etc.)
    - `message`: Detailed message about the subscription status

#### City Database Configurations

- **Endpoint**: `/api/city_management/city-db-configs/`
- **Methods**: GET, POST, PUT, PATCH, DELETE
- **Description**: Full CRUD operations for city database configurations
- **Request/Response Fields**:
  - `city`: City ID
  - `db_engine`: Database engine
  - `db_name`: Database name
  - `db_user`: Database user
  - `db_host`: Database host
  - `db_port`: Database port
  - `db_password`: Database password (write-only)

### Subscriptions

Base path: `/api/subscriptions/`

#### App Subscriptions

- **Endpoint**: `/api/subscriptions/subscriptions/`
- **Methods**: GET, POST, PUT, PATCH, DELETE
- **Description**: Full CRUD operations for app subscriptions
- **Request/Response Fields**:
  - `id`: Subscription ID
  - `start_date`: Start date of the subscription
  - `end_date`: End date of the subscription
  - `grace_period_end_date`: End date of the grace period
  - `is_active`: Whether the subscription is active
  - `status_message`: Status message for the subscription

#### Subscription Messages

- **Endpoint**: `/api/subscriptions/messages/`
- **Methods**: GET, POST, PUT, PATCH, DELETE
- **Description**: Full CRUD operations for subscription messages
- **Request/Response Fields**:
  - `id`: Message ID
  - `status`: Status of the subscription (e.g., active, expired, grace)
  - `message_template`: Template for the message to be displayed

## Error Handling

Errors are returned with appropriate HTTP status codes and error messages in the response body. The project uses custom error handling through `city_management.error_utils.exception_handler`.

## Pagination

The API uses Django REST Framework's default pagination with a page size of 10.

## Examples

### Get all cities

**Request**:
```
GET /api/city_management/cities/
```

**Response**:
```json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "New York",
      "db_config": {
        "city": 1,
        "db_engine": "django.db.backends.sqlite3",
        "db_name": "new_york.db",
        "db_user": "user",
        "db_host": "localhost",
        "db_port": "5432"
      }
    },
    {
      "id": 2,
      "name": "Los Angeles",
      "db_config": {
        "city": 2,
        "db_engine": "django.db.backends.sqlite3",
        "db_name": "los_angeles.db",
        "db_user": "user",
        "db_host": "localhost",
        "db_port": "5432"
      }
    }
  ]
}
```

### Get subscription status for cities

**Request**:
```
GET /api/city_management/cities-with-subscription/
```

**Response**:
```json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "New York",
      "subscription_status": {
        "status": "active",
        "message": "Subscription is active"
      }
    },
    {
      "id": 2,
      "name": "Los Angeles",
      "subscription_status": {
        "status": "grace",
        "message": "Your subscription has expired but you are in the grace period. Please renew your subscription."
      }
    }
  ]
}
```

### Create a new subscription

**Request**:
```
POST /api/subscriptions/subscriptions/
Content-Type: application/json

{
  "start_date": "2023-01-01T00:00:00Z",
  "end_date": "2023-12-31T23:59:59Z",
  "grace_period_end_date": "2024-01-15T23:59:59Z",
  "is_active": true
}
```

**Response**:
```json
{
  "id": 3,
  "start_date": "2023-01-01T00:00:00Z",
  "end_date": "2023-12-31T23:59:59Z",
  "grace_period_end_date": "2024-01-15T23:59:59Z",
  "is_active": true,
  "status_message": "Subscription is active"
}
```