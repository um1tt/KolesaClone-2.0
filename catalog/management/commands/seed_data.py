import random
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

from locations.models import Country, City
from catalog.models import (
    Make,
    CarModel,
    BodyType,
    FuelType,
    Transmission,
    DriveType,
    Color,
    Feature,
)
from listings.models import Listing

User = get_user_model()


class Command(BaseCommand):
    help = "Fill database with seed data and random listings"

    def handle(self, *args, **kwargs):
        self.stdout.write("Seeding database...")

        kz, _ = Country.objects.get_or_create(name="Kazakhstan")

        city_names = ["Uralsk", "Almaty", "Astana", "Atyrau", "Aktobe"]
        cities = []
        for city_name in city_names:
            city, _ = City.objects.get_or_create(country=kz, name=city_name)
            cities.append(city)

        make_models_map = {
            "BMW": ["X5", "5 Series", "3 Series", "X6"],
            "Toyota": ["Camry", "Corolla", "Land Cruiser"],
            "Lexus": ["IS 350", "RX 350", "LX 570"],
            "Mercedes-Benz": ["E-Class", "S-Class", "GLE"],
            "Hyundai": ["Sonata", "Elantra", "Santa Fe"],
        }

        makes = {}
        car_models = []

        for make_name, model_names in make_models_map.items():
            make, _ = Make.objects.get_or_create(name=make_name)
            makes[make_name] = make

            for model_name in model_names:
                model, _ = CarModel.objects.get_or_create(make=make, name=model_name)
                car_models.append(model)

        body_types = []
        for name in ["Sedan", "SUV", "Coupe", "Hatchback"]:
            obj, _ = BodyType.objects.get_or_create(name=name)
            body_types.append(obj)

        fuel_types = []
        for name in ["Petrol", "Diesel", "Hybrid", "Electric"]:
            obj, _ = FuelType.objects.get_or_create(name=name)
            fuel_types.append(obj)

        transmissions = []
        for name in ["Automatic", "Manual", "CVT"]:
            obj, _ = Transmission.objects.get_or_create(name=name)
            transmissions.append(obj)

        drive_types = []
        for name in ["FWD", "RWD", "AWD"]:
            obj, _ = DriveType.objects.get_or_create(name=name)
            drive_types.append(obj)

        colors = []
        for name in ["Black", "White", "Silver", "Blue", "Gray", "Red"]:
            obj, _ = Color.objects.get_or_create(name=name)
            colors.append(obj)

        features = []
        for name in [
            "Camera",
            "Leather",
            "Heated seats",
            "CarPlay",
            "Cruise control",
            "Panorama",
            "Navigation",
            "Parking sensors",
        ]:
            obj, _ = Feature.objects.get_or_create(name=name)
            features.append(obj)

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

        Listing.objects.all().delete()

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

        for i in range(20):
            user = random.choice(users)
            city = random.choice(cities)
            car_model = random.choice(car_models)
            make = car_model.make

            year = random.randint(2008, 2024)
            mileage = random.randint(20000, 250000)
            body_type = random.choice(body_types)
            fuel_type = random.choice(fuel_types)
            transmission = random.choice(transmissions)
            drive_type = random.choice(drive_types)
            color = random.choice(colors)

            engine_volume = Decimal(str(random.choice([1.6, 2.0, 2.5, 3.0, 3.5, 4.4])))
            power_hp = random.randint(100, 450)
            price_kzt = random.randint(4000000, 30000000)
            status = random.choice(statuses)

            vin = f"VIN{i+1:05d}{random.randint(10000, 99999)}"

            listing = Listing.objects.create(
                user=user,
                city=city,
                make=make,
                car_model=car_model,
                year=year,
                mileage_km=mileage,
                body_type=body_type,
                fuel_type=fuel_type,
                transmission=transmission,
                drive_type=drive_type,
                color=color,
                engine_volume_l=engine_volume,
                power_hp=power_hp,
                vin=vin,
                description=random.choice(descriptions),
                price_kzt=price_kzt,
                status=status,
                contact_name=f"{user.first_name} {user.last_name}",
                contact_phone=user.phone or "+77000000000",
            )

            selected_features = random.sample(features, k=random.randint(2, 5))
            listing.features.set(selected_features)

        self.stdout.write(self.style.SUCCESS("Seed data with random listings created successfully"))