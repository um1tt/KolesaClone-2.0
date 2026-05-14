from typing import Any

from django.contrib.auth import get_user_model
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    """Serializer for user registration with JWT tokens."""

    password = serializers.CharField(write_only=True, min_length=6)
    refresh = serializers.CharField(read_only=True)
    access = serializers.CharField(read_only=True)

    class Meta:
        model = User
        fields = (
            "id",
            "email",
            "phone",
            "first_name",
            "last_name",
            "password",
            "refresh",
            "access",
        )
        read_only_fields = ("id", "refresh", "access")

    def create(self, validated_data: dict[str, Any]) -> User:
        """Create a new user with hashed password."""
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

    def validate_email(self, value: str) -> str:
        """Validate that email is unique."""
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "User with this email already exists."
            )
        return value

    def to_representation(self, instance: User) -> dict[str, Any]:
        """Return user data with JWT refresh and access tokens."""
        data = super().to_representation(instance)
        refresh = RefreshToken.for_user(instance)
        data["refresh"] = str(refresh)
        data["access"] = str(refresh.access_token)
        return data


class UserSerializer(serializers.ModelSerializer):
    """Serializer for current user read operations."""

    class Meta:
        model = User
        fields = (
            "id",
            "email",
            "phone",
            "first_name",
            "last_name",
            "avatar",
        )
        read_only_fields = (
            "id",
            "email",
        )


class UserUpdateSerializer(serializers.ModelSerializer):
    """Serializer for current user update operations."""

    class Meta:
        model = User
        fields = (
            "phone",
            "first_name",
            "last_name",
            "avatar",
        )