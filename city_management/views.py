from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.reverse import reverse
from django.contrib.auth.models import User
from .models import City, CityDatabaseConfig
from .serializers import UserSerializer, CitySerializer, CityDatabaseConfigSerializer, CityWithSubscriptionSerializer


class CityWithSubscriptionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint that lists all cities with their subscription status.
    """
    queryset = City.objects.all().order_by('name')
    serializer_class = CityWithSubscriptionSerializer