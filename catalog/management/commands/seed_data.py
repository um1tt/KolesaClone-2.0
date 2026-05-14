import random
from decimal import Decimal
from typing import Any

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandParser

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


class Command(BaseCommand):
    """Management command for filling database with demo records."""

    help = "Fill database with seed data and random listings"

    def add_arguments(self, parser: CommandParser) -> None:
        """Add command arguments."""
        parser.add_argument(
            "--listings",
            type=int,
            default=20,
            help="Number of listings to create",
        )

    def handle(self, *args: Any, **options: Any) -> None:
        """Run database seeding."""
        listings_count = options["listings"]

        self.stdout.write("Seeding database...")

        country, _ = Country.objects.get_or_create(name="Kazakhstan")

        cities = self._create_cities(country)
        car_models = self._create_catalog_models()
        body_types = self._create_simple_objects(
            BodyType,
            ["Sedan", "SUV", "Coupe", "Hatchback"],
        )
        fuel_types = self._create_simple_objects(
            FuelType,
            ["Petrol", "Diesel", "Hybrid", "Electric"],
        )
        transmissions = self._create_simple_objects(
            Transmission,
            ["Automatic", "Manual", "CVT"],
        )
        drive_types = self._create_simple_objects(
            DriveType,
            ["FWD", "RWD", "AWD"],
        )
        colors = self._create_simple_objects(
            Color,
            ["Black", "White", "Silver", "Blue", "Gray", "Red"],
        )
        features = self._create_simple_objects(
            Feature,
            [
                "Camera",
                "Leather",
                "Heated seats",
                "CarPlay",
                "Cruise control",
                "Panorama",
                "Navigation",
                "Parking sensors",
            ],
        )
        users = self._create_users()

        Listing.objects.all().delete()

        for index in range(listings_count):
            listing = self._create_listing(
                index=index,
                users=users,
                cities=cities,
                car_models=car_models,
                body_types=body_types,
                fuel_types=fuel_types,
                transmissions=transmissions,
                drive_types=drive_types,
                colors=colors,
            )

            selected_features = random.sample(
                features,
                k=random.randint(2, min(5, len(features))),
            )
            listing.features.set(selected_features)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed data created successfully. Listings: {listings_count}"
            )
        )

    def _create_cities(self, country: Country) -> list[City]:
        """Create and return demo cities."""
        city_names = ["Uralsk", "Almaty", "Astana", "Atyrau", "Aktobe"]
        cities = []

        for city_name in city_names:
            city, _ = City.objects.get_or_create(
                country=country,
                name=city_name,
            )
            cities.append(city)

        return cities

    def _create_catalog_models(self) -> list[CarModel]:
        """Create and return demo car models with makes."""
        make_models_map = {
            "BMW": ["X5", "5 Series", "3 Series", "X6"],
            "Toyota": ["Camry", "Corolla", "Land Cruiser"],
            "Lexus": ["IS 350", "RX 350", "LX 570"],
            "Mercedes-Benz": ["E-Class", "S-Class", "GLE"],
            "Hyundai": ["Sonata", "Elantra", "Santa Fe"],
        }

        car_models = []

        for make_name, model_names in make_models_map.items():
            make, _ = Make.objects.get_or_create(name=make_name)

            for model_name in model_names:
                model, _ = CarModel.objects.get_or_create(
                    make=make,
                    name=model_name,
                )
                car_models.append(model)

        return car_models

    def _create_simple_objects(self, model_class: Any, names: list[str]) -> list[Any]:
        """Create simple catalog objects by names."""
        objects = []

        for name in names:
            obj, _ = model_class.objects.get_or_create(name=name)
            objects.append(obj)

        return objects

    def _create_users(self) -> list[User]:
        """Create and return demo users."""
        users_data = [
            {
                "email": "user1@gmail.com",
                "phone": "87001111111",
                "first_name": "Amir",
                "last_name": "Kana",
            },
            {
                "email": "user2@gmail.com",
                "phone": "87002222222",
                "first_name": "Ali",
                "last_name": "Test",
            },
            {
                "email": "user3@gmail.com",
                "phone": "87003333333",
                "first_name": "Dias",
                "last_name": "Bek",
            },
            {
                "email": "user4@gmail.com",
                "phone": "87004444444",
                "first_name": "Nurs",
                "last_name": "Aman",
            },
        ]

        users = []

        for user_data in users_data:
            user, created = User.objects.get_or_create(
                email=user_data["email"],
                defaults={
                    "phone": user_data["phone"],
                    "first_name": user_data["first_name"],
                    "last_name": user_data["last_name"],
                    "is_active": True,
                },
            )

            if created:
                user.set_password("User12345!")
                user.save()

            users.append(user)

        return users

    def _create_listing(
        self,
        index: int,
        users: list[User],
        cities: list[City],
        car_models: list[CarModel],
        body_types: list[BodyType],
        fuel_types: list[FuelType],
        transmissions: list[Transmission],
        drive_types: list[DriveType],
        colors: list[Color],
    ) -> Listing:
        """Create and return one random listing."""
        descriptions = [
            "Car in good condition",
            "Well maintained vehicle",
            "Urgent sale",
            "Original paint, no accidents",
            "Good family car",
            "Clean interior and exterior",
            "Ready for daily use",
            "Investment-worthy condition",
        ]
        statuses = ["published", "draft", "sold"]

        user = random.choice(users)
        car_model = random.choice(car_models)

        return Listing.objects.create(
            user=user,
            city=random.choice(cities),
            make=car_model.make,
            car_model=car_model,
            year=random.randint(2008, 2024),
            mileage_km=random.randint(20_000, 250_000),
            body_type=random.choice(body_types),
            fuel_type=random.choice(fuel_types),
            transmission=random.choice(transmissions),
            drive_type=random.choice(drive_types),
            color=random.choice(colors),
            engine_volume_l=Decimal(
                str(random.choice([1.6, 2.0, 2.5, 3.0, 3.5, 4.4]))
            ),
            power_hp=random.randint(100, 450),
            vin=f"VIN{index + 1:05d}{random.randint(10000, 99999)}",
            description=random.choice(descriptions),
            price_kzt=random.randint(4_000_000, 30_000_000),
            status=random.choice(statuses),
            contact_name=f"{user.first_name} {user.last_name}",
            contact_phone=user.phone or "+77000000000",
        )