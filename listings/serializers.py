from rest_framework import serializers

from catalog.models import Feature
from catalog.serializers import (
    BodyTypeSerializer,
    CarModelSerializer,
    ColorSerializer,
    DriveTypeSerializer,
    FuelTypeSerializer,
    MakeSerializer,
    TransmissionSerializer,
)
from locations.serializers import CitySerializer

from .models import Listing


class ListingListSerializer(serializers.ModelSerializer):
    """Serializer for listing objects in list endpoint."""

    make = MakeSerializer(read_only=True)
    car_model = CarModelSerializer(read_only=True)
    city = CitySerializer(read_only=True)

    class Meta:
        model = Listing
        fields = (
            "id",
            "make",
            "car_model",
            "city",
            "year",
            "price_kzt",
            "mileage_km",
            "status",
            "created_at",
        )


class ListingDetailSerializer(serializers.ModelSerializer):
    """Serializer for detailed listing representation."""

    user = serializers.ReadOnlyField(source="user.id")
    city = CitySerializer(read_only=True)
    make = MakeSerializer(read_only=True)
    car_model = CarModelSerializer(read_only=True)
    body_type = BodyTypeSerializer(read_only=True)
    fuel_type = FuelTypeSerializer(read_only=True)
    transmission = TransmissionSerializer(read_only=True)
    drive_type = DriveTypeSerializer(read_only=True)
    color = ColorSerializer(read_only=True)
    features = serializers.StringRelatedField(many=True)
    full_title = serializers.SerializerMethodField()

    class Meta:
        model = Listing
        fields = (
            "id",
            "user",
            "full_title",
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

    def get_full_title(self, obj: Listing) -> str:
        """Return human-readable listing title."""
        return f"{obj.make} {obj.car_model} {obj.year}"


class ListingCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating listing objects."""

    features = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Feature.objects.all(),
        required=False,
    )

    class Meta:
        model = Listing
        fields = (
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
        )


class ListingUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating listing objects."""

    features = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Feature.objects.all(),
        required=False,
    )

    class Meta:
        model = Listing
        fields = (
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
        )