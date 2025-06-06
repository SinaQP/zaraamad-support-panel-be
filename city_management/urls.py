from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create a router and register our viewsets with it
router = DefaultRouter()
router.register(r'users', views.UserViewSet, basename='user')
router.register(r'cities', views.CityViewSet, basename='city')
router.register(r'cities-with-subscription', views.CityWithSubscriptionViewSet, basename='city-subscription')
router.register(r'city-db-configs', views.CityDatabaseConfigViewSet, basename='city-db-config')

# The API URLs are determined automatically by the router
urlpatterns = [
    path('', views.api_root),
    path('', include(router.urls)),
]