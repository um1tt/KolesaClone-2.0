from typing import Any

from drf_spectacular.utils import OpenApiExample, extend_schema
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.response import Response
from .serializers import RegisterSerializer, UserSerializer, UserUpdateSerializer
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


class AuthViewSet(viewsets.GenericViewSet):
    """ViewSet for user registration."""

    serializer_class = RegisterSerializer
    permission_classes = (permissions.AllowAny,)

    @extend_schema(
        summary="Register new user",
        description=(
            "Creates a new user account. "
            "Permission: available for unauthenticated users."
        ),
        request=RegisterSerializer,
        responses={201: RegisterSerializer, 400: dict},
        tags=["Authentication"],
        examples=[
            OpenApiExample(
                "Register example",
                value={
                    "email": "user@example.com",
                    "password": "strong_password123",
                    "first_name": "Amir",
                    "last_name": "Kanaliev",
                },
                request_only=True,
            )
        ],
    )
    def create(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        """Create a new user account."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class UserViewSet(viewsets.GenericViewSet):
    """ViewSet for current authenticated user."""

    serializer_class = UserSerializer
    permission_classes = (permissions.IsAuthenticated,)

    @extend_schema(
        summary="Get current user",
        description="Returns current authenticated user profile. Permission: authenticated users only.",
        responses={200: UserSerializer, 401: dict},
        tags=["Users"],
    )
    @action(detail=False, methods=["get", "patch"], url_path="me")
    def me(self, request: Request) -> Response:
        """Return or update current authenticated user."""
        if request.method == "GET":
            serializer = self.get_serializer(request.user)
            return Response(serializer.data)

        serializer = self.get_serializer(
            request.user,
            data=request.data,
            partial=True,
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    
    def get_serializer_class(self) -> type[UserSerializer | UserUpdateSerializer]:
        """Return serializer depending on request method."""
        if self.request.method == "PATCH":
            return UserUpdateSerializer
        return UserSerializer
    

@extend_schema(
    summary="Login user",
    description="Authenticates user and returns JWT access and refresh tokens.",
    tags=["Authentication"],
)
class CustomTokenObtainPairView(TokenObtainPairView):
    """View for obtaining JWT token pair."""


@extend_schema(
    summary="Refresh access token",
    description="Refreshes JWT access token using refresh token.",
    tags=["Authentication"],
)
class CustomTokenRefreshView(TokenRefreshView):
    """View for refreshing JWT access token."""