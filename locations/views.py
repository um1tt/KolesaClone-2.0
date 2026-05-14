from django.db.models import QuerySet
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import permissions, viewsets

from .models import City, Country
from .serializers import CitySerializer, CountrySerializer


@extend_schema_view(
    list=extend_schema(
        summary="Get countries",
        description="Returns all available countries.",
        tags=["Locations"],
    ),
    retrieve=extend_schema(
        summary="Get country details",
        description="Returns one country by ID.",
        tags=["Locations"],
    ),
)
class CountryViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for countries."""

    serializer_class = CountrySerializer
    permission_classes = (permissions.AllowAny,)

    def get_queryset(self) -> QuerySet[Country]:
        """Return all not deleted countries."""
        return Country.objects.filter(is_deleted=False)


@extend_schema_view(
    list=extend_schema(
        summary="Get cities",
        description="Returns all available cities with related country.",
        tags=["Locations"],
    ),
    retrieve=extend_schema(
        summary="Get city details",
        description="Returns one city by ID.",
        tags=["Locations"],
    ),
)
class CityViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for cities."""

    serializer_class = CitySerializer
    permission_classes = (permissions.AllowAny,)

    def get_queryset(self) -> QuerySet[City]:
        """Return optimized city queryset."""
        queryset = City.objects.filter(is_deleted=False).select_related("country")

        country_id = self.request.query_params.get("country")
        if country_id:
            queryset = queryset.filter(country_id=country_id)

        return queryset