from rest_framework import serializers
from .models import Make, CarModel, Feature


class MakeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Make
        fields = ("id", "name")


class CarModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarModel
        fields = ("id", "make", "name")


class FeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feature
        fields = ("id", "name")