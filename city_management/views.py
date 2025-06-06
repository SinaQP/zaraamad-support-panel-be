from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.reverse import reverse
from django.contrib.auth.models import User
from .models import City, CityDatabaseConfig
from .serializers import UserSerializer, CitySerializer, CityDatabaseConfigSerializer, CityWithSubscriptionSerializer


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint that allows users to be viewed.
    """
    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = UserSerializer


class CityViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows cities to be viewed or edited.
    """
    queryset = City.objects.all().order_by('name')
    serializer_class = CitySerializer


class CityWithSubscriptionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint that lists all cities with their subscription status.
    """
    queryset = City.objects.all().order_by('name')
    serializer_class = CityWithSubscriptionSerializer


class CityDatabaseConfigViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows city database configurations to be viewed or edited.
    """
    queryset = CityDatabaseConfig.objects.all()
    serializer_class = CityDatabaseConfigSerializer


@api_view(['GET'])
def api_root(request, format=None):
    """
    API root endpoint for city management app.
    """
    return Response({
        'users': reverse('user-list', request=request, format=format),
        'cities': reverse('city-list', request=request, format=format),
        'cities-with-subscription': reverse('city-subscription-list', request=request, format=format),
        'city-db-configs': reverse('city-db-config-list', request=request, format=format),
    })