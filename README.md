# KolesaClone 2.0

KolesaClone 2.0 is a Django REST Framework backend project for a car marketplace platform.  
The project includes JWT authentication, custom user model, listing management, catalog and location APIs, Swagger/ReDoc documentation, Redis, Celery, WebSocket notifications, Docker, tests, logging, localization, and management commands. Project made by Mannapov Aibek, Sainov Shadiyar and Tukenov Aslan.

## Main Features

- Custom User model with email-based authentication
- JWT authentication with access and refresh tokens
- CRUD API for car listings
- Catalog API for makes, models, features and car attributes
- Location API for countries and cities
- Custom permissions for owner-only actions
- Separate serializers for read/create/update operations
- Filtering for GET endpoints
- Optimized querysets with `select_related` and `prefetch_related`
- Swagger and ReDoc API documentation
- Unit tests for API endpoints
- Management command for database seeding
- Docker and Docker Compose support
- Redis integration
- Celery worker and Celery Beat periodic tasks
- WebSocket notifications with Django Channels
- Localization and internationalization settings
- Configured logging
- Shell scripts for common commands
- ER diagram included in the project

## Technologies

- Python 3.12
- Django 5.2
- Django REST Framework
- Simple JWT
- drf-spectacular
- django-filter
- PostgreSQL / SQLite
- Redis
- Celery
- Django Channels
- Daphne
- Docker
- Docker Compose
- Pytest / Django TestCase

## Project Structure

```text
KolesaClone-2.0/
├── accounts/
├── catalog/
├── locations/
├── listings/
├── core/
├── scripts/
├── logs/
├── locale/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── manage.py
└── README.md
