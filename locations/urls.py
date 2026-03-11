from django.urls import path
from .views import CountryListView, CityListView

urlpatterns = [
    path("locations/countries/", CountryListView.as_view(), name="country-list"),
    path("locations/cities/", CityListView.as_view(), name="city-list"),
]