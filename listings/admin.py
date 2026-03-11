from django.contrib import admin
from .models import Listing


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "make",
        "car_model",
        "year",
        "city",
        "price_kzt",
        "status",
        "mileage_km",
        "fuel_type",
        "transmission",
        "drive_type",
        "color",
        "contact_name",
        "contact_phone",
        "created_at",
    )
    list_filter = (
        "status",
        "city",
        "make",
        "fuel_type",
        "transmission",
        "drive_type",
        "color",
        "year",
    )
    search_fields = (
        "vin",
        "description",
        "contact_name",
        "contact_phone",
        "user__email",
        "make__name",
        "car_model__name",
        "city__name",
    )
    filter_horizontal = ("features",)

    fieldsets = (
        ("Owner", {
            "fields": ("user",)
        }),
        ("Main info", {
            "fields": (
                "city",
                "make",
                "car_model",
                "year",
                "mileage_km",
                "price_kzt",
                "status",
            )
        }),
        ("Specifications", {
            "fields": (
                "body_type",
                "fuel_type",
                "transmission",
                "drive_type",
                "color",
                "engine_volume_l",
                "power_hp",
                "vin",
            )
        }),
        ("Additional options", {
            "fields": ("features", "description")
        }),
        ("Contacts", {
            "fields": ("contact_name", "contact_phone")
        }),
        ("Service fields", {
            "fields": ("is_deleted", "deleted_at", "created_at", "updated_at")
        }),
    )

    readonly_fields = ("created_at", "updated_at", "deleted_at")