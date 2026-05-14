from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CarModelViewSet, FeatureViewSet, MakeViewSet

router = DefaultRouter()
router.register("makes", MakeViewSet, basename="make")
router.register("models", CarModelViewSet, basename="model")
router.register("features", FeatureViewSet, basename="feature")

urlpatterns = [
    path("", include(router.urls)),
]