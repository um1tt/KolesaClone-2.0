from django.urls import path
from .views import (
    ListingListView,
    ListingCreateView,
    ListingDetailView,
    ListingUpdateView,
    ListingDeleteView,
    MyListingsView,
)

urlpatterns = [
    path("listings/", ListingListView.as_view(), name="listing-list"),
    path("listings/create/", ListingCreateView.as_view(), name="listing-create"),
    path("listings/my/", MyListingsView.as_view(), name="my-listings"),
    path("listings/<int:pk>/", ListingDetailView.as_view(), name="listing-detail"),
    path("listings/<int:pk>/update/", ListingUpdateView.as_view(), name="listing-update"),
    path("listings/<int:pk>/delete/", ListingDeleteView.as_view(), name="listing-delete"),
]