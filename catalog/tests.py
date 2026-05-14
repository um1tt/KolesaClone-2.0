from rest_framework import status
from rest_framework.test import APITestCase

from catalog.models import CarModel, Feature, Make


class CatalogEndpointTests(APITestCase):
    """Tests for catalog endpoints."""

    def setUp(self):
        """Prepare catalog data."""
        self.make = Make.objects.create(name="Toyota")
        self.car_model = CarModel.objects.create(name="Camry", make=self.make)
        self.feature = Feature.objects.create(name="Camera")

    def test_get_makes_success(self):
        response = self.client.get("/api/catalog/makes/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_make_detail_success(self):
        response = self.client.get(f"/api/catalog/makes/{self.make.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_make_not_found_bad(self):
        response = self.client.get("/api/catalog/makes/99999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_get_models_success(self):
        response = self.client.get("/api/catalog/models/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_model_not_found_bad(self):
        response = self.client.get("/api/catalog/models/99999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_get_features_success(self):
        response = self.client.get("/api/catalog/features/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_feature_not_found_bad(self):
        response = self.client.get("/api/catalog/features/99999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)