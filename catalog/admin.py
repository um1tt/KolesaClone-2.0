from django.contrib import admin
from .models import Make, CarModel, BodyType, FuelType, Transmission, DriveType, Color, Feature

admin.site.register(Make)
admin.site.register(CarModel)
admin.site.register(BodyType)
admin.site.register(FuelType)
admin.site.register(Transmission)
admin.site.register(DriveType)
admin.site.register(Color)
admin.site.register(Feature)