from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import AuthViewSet, CustomTokenObtainPairView, CustomTokenRefreshView, UserViewSet


from .views import AuthViewSet, UserViewSet

router = DefaultRouter()
router.register("auth/register", AuthViewSet, basename="auth-register")
router.register("users", UserViewSet, basename="user")

urlpatterns = [
    path("", include(router.urls)),
    path("auth/login/", CustomTokenObtainPairView.as_view(), name="auth-login"),
    path("auth/refresh/", CustomTokenRefreshView.as_view(), name="auth-refresh"),
]