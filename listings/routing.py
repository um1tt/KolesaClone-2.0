from django.urls import path

from .consumers import ListingNotificationConsumer

websocket_urlpatterns = [
    path(
        "ws/listings/notifications/",
        ListingNotificationConsumer.as_asgi(),
    ),
]