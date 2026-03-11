import django_filters
from .models import Listing


class ListingFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name="price_kzt", lookup_expr="gte")
    max_price = django_filters.NumberFilter(field_name="price_kzt", lookup_expr="lte")
    min_year = django_filters.NumberFilter(field_name="year", lookup_expr="gte")
    max_year = django_filters.NumberFilter(field_name="year", lookup_expr="lte")
    make = django_filters.NumberFilter(field_name="make_id")
    city = django_filters.NumberFilter(field_name="city_id")
    fuel_type = django_filters.NumberFilter(field_name="fuel_type_id")

    ordering = django_filters.OrderingFilter(
        fields=(
            ("price_kzt", "price_kzt"),
            ("year", "year"),
            ("created_at", "created_at"),
        )
    )

    class Meta:
        model = Listing
        fields = ["status", "make", "city", "fuel_type"]