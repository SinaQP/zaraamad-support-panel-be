from rest_framework import viewsets
from .models import City
from .serializers import CityWithSubscriptionSerializer


class CityWithSubscriptionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint that lists all cities with their subscription status.
    """
    queryset = City.objects.all().order_by('name')
    serializer_class = CityWithSubscriptionSerializer