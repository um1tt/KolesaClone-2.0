from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from catalog.models import (
    BodyType,
    CarModel,
    Color,
    DriveType,
    Feature,
    FuelType,
    Make,
    Transmission,
)
from listings.models import Listing
from locations.models import City, Country

User = get_user_model()


class ListingEndpointTests(APITestCase):
    """Tests for listing endpoints."""

    def setUp(self):
        """Prepare listing data."""
        self.user = User.objects.create_user(
            email="owner@gmail.com",
            phone="87000000000",
            password="Test12345!",
        )
        self.other_user = User.objects.create_user(
            email="other@gmail.com",
            phone="87001111111",
            password="Test12345!",
        )

        self.country = Country.objects.create(name="Kazakhstan")
        self.city = City.objects.create(name="Almaty", country=self.country)
        self.make = Make.objects.create(name="Toyota")
        self.car_model = CarModel.objects.create(name="Camry", make=self.make)
        self.body_type = BodyType.objects.create(name="Sedan")
        self.fuel_type = FuelType.objects.create(name="Petrol")
        self.transmission = Transmission.objects.create(name="Automatic")
        self.drive_type = DriveType.objects.create(name="FWD")
        self.color = Color.objects.create(name="Black")
        self.feature = Feature.objects.create(name="Camera")

        self.listing = Listing.objects.create(
            user=self.user,
            city=self.city,
            make=self.make,
            car_model=self.car_model,
            body_type=self.body_type,
            fuel_type=self.fuel_type,
            transmission=self.transmission,
            drive_type=self.drive_type,
            color=self.color,
            year=2020,
            mileage_km=100000,
            engine_volume_l=2.5,
            power_hp=180,
            vin="TESTVIN12345",
            description="Good car",
            price_kzt=10000000,
            status="published",
            contact_name="Owner",
            contact_phone="87000000000",
        )
        self.listing.features.add(self.feature)

    def payload(self):
        """Return valid listing payload."""
        return {
            "city": self.city.id,
            "make": self.make.id,
            "car_model": self.car_model.id,
            "body_type": self.body_type.id,
            "fuel_type": self.fuel_type.id,
            "transmission": self.transmission.id,
            "drive_type": self.drive_type.id,
            "color": self.color.id,
            "year": 2021,
            "mileage_km": 50000,
            "engine_volume_l": "2.5",
            "power_hp": 181,
            "vin": "NEWVIN12345",
            "description": "New test listing",
            "price_kzt": 12000000,
            "status": "published",
            "features": [self.feature.id],
            "contact_name": "Owner",
            "contact_phone": "87000000000",
        }

    def test_get_listings_success(self):
        response = self.client.get("/api/listings/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_listing_detail_success(self):
        response = self.client.get(f"/api/listings/{self.listing.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_listing_not_found_bad(self):
        response = self.client.get("/api/listings/99999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_create_listing_success(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.post("/api/listings/", self.payload())
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_listing_unauthorized_bad(self):
        response = self.client.post("/api/listings/", self.payload())
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_listing_invalid_data_bad(self):
        self.client.force_authenticate(user=self.user)
        data = self.payload()
        data["year"] = "wrong"
        response = self.client.post("/api/listings/", data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_update_listing_success(self):
        self.client.force_authenticate(user=self.user)
        data = self.payload()
        data["price_kzt"] = 15000000
        response = self.client.put(f"/api/listings/{self.listing.id}/", data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_update_listing_unauthorized_bad(self):
        response = self.client.put(f"/api/listings/{self.listing.id}/", self.payload())
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_update_listing_not_owner_bad(self):
        self.client.force_authenticate(user=self.other_user)
        response = self.client.put(f"/api/listings/{self.listing.id}/", self.payload())
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_patch_listing_success(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.patch(
            f"/api/listings/{self.listing.id}/",
            {"price_kzt": 13000000},
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_patch_listing_unauthorized_bad(self):
        response = self.client.patch(
            f"/api/listings/{self.listing.id}/",
            {"price_kzt": 13000000},
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_patch_listing_not_owner_bad(self):
        self.client.force_authenticate(user=self.other_user)
        response = self.client.patch(
            f"/api/listings/{self.listing.id}/",
            {"price_kzt": 13000000},
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_delete_listing_success(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(f"/api/listings/{self.listing.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_delete_listing_unauthorized_bad(self):
        response = self.client.delete(f"/api/listings/{self.listing.id}/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_delete_listing_not_owner_bad(self):
        self.client.force_authenticate(user=self.other_user)
        response = self.client.delete(f"/api/listings/{self.listing.id}/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_get_my_listings_success(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get("/api/listings/my/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_my_listings_unauthorized_bad(self):
        response = self.client.get("/api/listings/my/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_filter_listings_by_make_success(self):
        response = self.client.get(f"/api/listings/?make={self.make.id}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)