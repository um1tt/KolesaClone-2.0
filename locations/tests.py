from rest_framework import status
from rest_framework.test import APITestCase

from locations.models import City, Country


class LocationEndpointTests(APITestCase):
    """Tests for location endpoints."""

    def setUp(self):
        """Prepare location data."""
        self.country = Country.objects.create(name="Kazakhstan")
        self.city = City.objects.create(name="Almaty", country=self.country)

    def test_get_countries_success(self):
        response = self.client.get("/api/locations/countries/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_country_detail_success(self):
        response = self.client.get(f"/api/locations/countries/{self.country.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_country_not_found_bad(self):
        response = self.client.get("/api/locations/countries/99999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_get_cities_success(self):
        response = self.client.get("/api/locations/cities/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_city_detail_success(self):
        response = self.client.get(f"/api/locations/cities/{self.city.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_city_not_found_bad(self):
        response = self.client.get("/api/locations/cities/99999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)