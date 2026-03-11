from rest_framework.generics import ListAPIView
from .models import Country, City
from .serializers import CountrySerializer, CitySerializer


class CountryListView(ListAPIView):
    queryset = Country.objects.filter(is_deleted=False)
    serializer_class = CountrySerializer


class CityListView(ListAPIView):
    serializer_class = CitySerializer

    def get_queryset(self):
        queryset = City.objects.filter(is_deleted=False).select_related("country")
        country_id = self.request.query_params.get("country")
        if country_id:
            queryset = queryset.filter(country_id=country_id)
        return queryset