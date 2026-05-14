from django.db.models import QuerySet
from drf_spectacular.utils import extend_schema_view, extend_schema
from rest_framework import permissions, viewsets

from .models import CarModel, Feature, Make
from .serializers import (
    CarModelSerializer,
    FeatureSerializer,
    MakeSerializer,
)


@extend_schema_view(
    list=extend_schema(
        summary="Get car makes",
        description="Returns all available car manufacturers.",
        tags=["Catalog"],
    )
)
class MakeViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for car makes."""

    serializer_class = MakeSerializer
    permission_classes = (permissions.AllowAny,)

    def get_queryset(self) -> QuerySet[Make]:
        """Return optimized queryset."""
        return Make.objects.all()


@extend_schema_view(
    list=extend_schema(
        summary="Get car models",
        description="Returns all available car models.",
        tags=["Catalog"],
    )
)
class CarModelViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for car models."""

    serializer_class = CarModelSerializer
    permission_classes = (permissions.AllowAny,)

    def get_queryset(self) -> QuerySet[CarModel]:
        """Return optimized queryset."""
        return CarModel.objects.select_related("make")


@extend_schema_view(
    list=extend_schema(
        summary="Get car features",
        description="Returns all available listing features.",
        tags=["Catalog"],
    )
)
class FeatureViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for features."""

    serializer_class = FeatureSerializer
    permission_classes = (permissions.AllowAny,)

    def get_queryset(self) -> QuerySet[Feature]:
        """Return optimized queryset."""
        return Feature.objects.all()