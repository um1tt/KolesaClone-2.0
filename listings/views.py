from rest_framework.generics import ListAPIView, RetrieveAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema

from .models import Listing
from .serializers import ListingSerializer
from .permissions import IsOwnerOrReadOnly
from .filters import ListingFilter


class ListingListView(ListAPIView):
    serializer_class = ListingSerializer
    filterset_class = ListingFilter

    queryset = (
        Listing.objects
        .filter(is_deleted=False, status="published")
        .select_related(
            "user", "city", "make", "car_model",
            "body_type", "fuel_type", "transmission",
            "drive_type", "color"
        )
        .prefetch_related("features")
    )


class ListingCreateView(CreateAPIView):
    serializer_class = ListingSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ListingDetailView(RetrieveAPIView):
    serializer_class = ListingSerializer
    permission_classes = [IsOwnerOrReadOnly]

    queryset = (
        Listing.objects
        .filter(is_deleted=False)
        .select_related(
            "user", "city", "make", "car_model",
            "body_type", "fuel_type", "transmission",
            "drive_type", "color"
        )
        .prefetch_related("features")
    )


class ListingUpdateView(UpdateAPIView):
    serializer_class = ListingSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]
    queryset = Listing.objects.filter(is_deleted=False)


class ListingDeleteView(DestroyAPIView):
    serializer_class = ListingSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]
    queryset = Listing.objects.filter(is_deleted=False)

    def perform_destroy(self, instance):
        instance.soft_delete()


class MyListingsView(ListAPIView):
    serializer_class = ListingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Listing.objects
            .filter(user=self.request.user, is_deleted=False)
            .select_related("city", "make", "car_model")
            .prefetch_related("features")
        )