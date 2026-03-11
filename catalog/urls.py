from django.urls import path
from .views import MakeListView, CarModelListView, FeatureListView

urlpatterns = [
    path("catalog/makes/", MakeListView.as_view(), name="make-list"),
    path("catalog/models/", CarModelListView.as_view(), name="car-model-list"),
    path("catalog/features/", FeatureListView.as_view(), name="feature-list"),
]