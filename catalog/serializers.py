from rest_framework import serializers

from .models import (
    BodyType,
    CarModel,
    Color,
    DriveType,
    Feature,
    FuelType,
    Make,
    Transmission,
)


class MakeSerializer(serializers.ModelSerializer):
    """Serializer for car make."""

    class Meta:
        model = Make
        fields = ("id", "name")


class CarModelSerializer(serializers.ModelSerializer):
    """Serializer for car model."""

    class Meta:
        model = CarModel
        fields = ("id", "name", "make")


class BodyTypeSerializer(serializers.ModelSerializer):
    """Serializer for body type."""

    class Meta:
        model = BodyType
        fields = ("id", "name")


class FuelTypeSerializer(serializers.ModelSerializer):
    """Serializer for fuel type."""

    class Meta:
        model = FuelType
        fields = ("id", "name")


class TransmissionSerializer(serializers.ModelSerializer):
    """Serializer for transmission."""

    class Meta:
        model = Transmission
        fields = ("id", "name")


class DriveTypeSerializer(serializers.ModelSerializer):
    """Serializer for drive type."""

    class Meta:
        model = DriveType
        fields = ("id", "name")


class ColorSerializer(serializers.ModelSerializer):
    """Serializer for color."""

    class Meta:
        model = Color
        fields = ("id", "name")


class FeatureSerializer(serializers.ModelSerializer):
    """Serializer for car feature."""

    class Meta:
        model = Feature
        fields = ("id", "name")