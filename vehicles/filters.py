import django_filters
from .models import Vehicle


class VehicleFilter(django_filters.FilterSet):
    vehicle_name = django_filters.CharFilter(field_name='vehicle_name',lookup_expr='iexact')
    vehicle_brand = django_filters.CharFilter(field_name='vehicle_brand',lookup_expr='icontains')
    # id = django_filters.RangeFilter(field_name='id')
    year_min = django_filters.CharFilter(method='vehicle_year',label='From year')
    year_max = django_filters.CharFilter(method='vehicle_year',label='To year')

    class Meta:
        model = Vehicle
        fields = ['vehicle_name','vehicle_brand','year_min','year_min']
    
    def vehicle_year(self,querset, name, value):
        if name == 'year_min':
            return querset.filter(vehicle_year__gte=value)
        elif name == 'year_min':
            return querset.filter(vehicle_year__lte=value)
        return querset