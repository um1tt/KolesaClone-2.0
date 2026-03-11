from rest_framework.generics import ListAPIView
from .models import Make, CarModel, Feature
from .serializers import MakeSerializer, CarModelSerializer, FeatureSerializer


class MakeListView(ListAPIView):
    queryset = Make.objects.filter(is_deleted=False)
    serializer_class = MakeSerializer


class CarModelListView(ListAPIView):
    serializer_class = CarModelSerializer

    def get_queryset(self):
        queryset = CarModel.objects.filter(is_deleted=False)
        make_id = self.request.query_params.get("make")
        if make_id:
            queryset = queryset.filter(make_id=make_id)
        return queryset


class FeatureListView(ListAPIView):
    queryset = Feature.objects.filter(is_deleted=False)
    serializer_class = FeatureSerializer