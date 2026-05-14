from typing import Type

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

from django.db.models import QuerySet
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import OpenApiExample, extend_schema, extend_schema_view
from rest_framework import permissions, serializers, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .filters import ListingFilter
from .models import Listing
from .permissions import IsOwnerOrReadOnly
from .serializers import (
    ListingCreateSerializer,
    ListingDetailSerializer,
    ListingListSerializer,
    ListingUpdateSerializer,
)


@extend_schema_view(
    list=extend_schema(
        summary="Get published listings",
        description=(
            "Returns published and not deleted car listings. "
            "Available for all users. Supports filtering and ordering."
        ),
        tags=["Listings"],
    ),
    retrieve=extend_schema(
        summary="Get listing details",
        description="Returns detailed information about one listing.",
        tags=["Listings"],
    ),
    create=extend_schema(
        summary="Create listing",
        description="Creates a new listing. Permission: authenticated users only.",
        tags=["Listings"],
        examples=[
            OpenApiExample(
                "Create listing example",
                value={
                    "city": 1,
                    "make": 1,
                    "car_model": 1,
                    "year": 2020,
                    "mileage_km": 55000,
                    "body_type": 1,
                    "fuel_type": 1,
                    "transmission": 1,
                    "drive_type": 1,
                    "color": 1,
                    "engine_volume_l": "2.5",
                    "power_hp": 181,
                    "vin": "JTDBR32E720000001",
                    "description": "Clean car in good condition.",
                    "price_kzt": 12500000,
                    "status": "published",
                    "features": [1, 2],
                    "contact_name": "Amir",
                    "contact_phone": "+77000000000",
                },
            )
        ],
    ),
    update=extend_schema(
        summary="Update listing",
        description="Updates listing. Permission: owner only.",
        tags=["Listings"],
    ),
    partial_update=extend_schema(
        summary="Partially update listing",
        description="Partially updates listing. Permission: owner only.",
        tags=["Listings"],
    ),
    destroy=extend_schema(
        summary="Soft delete listing",
        description="Soft deletes listing. Permission: owner only.",
        tags=["Listings"],
    ),
)
class ListingViewSet(viewsets.ModelViewSet):
    """ViewSet for listing CRUD operations."""

    filter_backends = (DjangoFilterBackend,)
    filterset_class = ListingFilter
    permission_classes = (IsOwnerOrReadOnly,)

    def get_queryset(self) -> QuerySet[Listing]:
        """Return optimized queryset depending on current action."""
        queryset = Listing.objects.filter(is_deleted=False)

        if self.action == "list":
            queryset = queryset.filter(status="published")

        return queryset.select_related(
            "user",
            "city",
            "make",
            "car_model",
            "body_type",
            "fuel_type",
            "transmission",
            "drive_type",
            "color",
        ).prefetch_related("features")

    def get_serializer_class(self) -> Type[serializers.ModelSerializer]:
        """Return serializer class for current action."""
        if self.action == "list":
            return ListingListSerializer
        if self.action == "create":
            return ListingCreateSerializer
        if self.action in ("update", "partial_update"):
            return ListingUpdateSerializer
        return ListingDetailSerializer

    def get_permissions(self) -> list[permissions.BasePermission]:
        """Return permissions depending on current action."""
        if self.action in ("create", "my"):
            return [permissions.IsAuthenticated()]
        return [permission() for permission in self.permission_classes]

    def perform_create(self, serializer: serializers.ModelSerializer) -> None:
        """Attach current authenticated user and send WebSocket notification."""
        listing = serializer.save(user=self.request.user)

        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            "listing_notifications",
            {
                "type": "listing_created",
                "message": "New listing has been created.",
                "listing_id": listing.id,
            },
        )

    def perform_destroy(self, instance: Listing) -> None:
        """Soft delete listing instead of permanent deletion."""
        instance.soft_delete()

    @extend_schema(
        summary="Get my listings",
        description="Returns listings created by current authenticated user.",
        tags=["Listings"],
    )
    @action(detail=False, methods=["get"], url_path="my")
    def my(self, request):
        """Return current user's listings."""
        queryset = self.get_queryset().filter(user=request.user)
        serializer = ListingListSerializer(queryset, many=True)
        return Response(serializer.data)