from rest_framework import serializers
from .models import Listing
from catalog.models import Feature


class ListingSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.id")
    features = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Feature.objects.all(),
        required=False,
    )

    class Meta:
        model = Listing
        fields = (
            "id",
            "user",
            "city",
            "make",
            "car_model",
            "year",
            "mileage_km",
            "body_type",
            "fuel_type",
            "transmission",
            "drive_type",
            "color",
            "engine_volume_l",
            "power_hp",
            "vin",
            "description",
            "price_kzt",
            "status",
            "features",
            "contact_name",
            "contact_phone",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "user", "created_at", "updated_at")