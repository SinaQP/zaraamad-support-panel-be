from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create a router and register our viewsets with it
router = DefaultRouter()
router.register(r'subscriptions', views.AppSubscriptionViewSet, basename='subscription')
router.register(r'messages', views.SubscriptionMessageViewSet, basename='subscription-message')

# The API URLs are determined automatically by the router
urlpatterns = [
    path('', views.api_root),
    path('', include(router.urls)),
]