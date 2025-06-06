from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.reverse import reverse
from .models import AppSubscription, SubscriptionMessage
from .serializers import AppSubscriptionSerializer, SubscriptionMessageSerializer


class AppSubscriptionViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows app subscriptions to be viewed or edited.
    """
    queryset = AppSubscription.objects.all().order_by('-end_date')
    serializer_class = AppSubscriptionSerializer


class SubscriptionMessageViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows subscription messages to be viewed or edited.
    """
    queryset = SubscriptionMessage.objects.all()
    serializer_class = SubscriptionMessageSerializer


@api_view(['GET'])
def api_root(request, format=None):
    """
    API root endpoint for subscriptions app.
    """
    return Response({
        'subscriptions': reverse('subscription-list', request=request, format=format),
        'messages': reverse('subscription-message-list', request=request, format=format),
    })
