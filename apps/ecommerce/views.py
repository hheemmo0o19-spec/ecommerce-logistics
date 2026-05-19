from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import EcommerceSite, Product, ProductSyncLog
from .serializers import EcommerceSiteSerializer, ProductSerializer, ProductSyncLogSerializer

class EcommerceSiteViewSet(viewsets.ModelViewSet):
    queryset = EcommerceSite.objects.all()
    serializer_class = EcommerceSiteSerializer
    filterset_fields = ['is_active', 'category']
    search_fields = ['name', 'category']

    @action(detail=True, methods=['post'])
    def sync_products(self, request, pk=None):
        site = self.get_object()
        # TODO: Implement product sync logic
        return Response({'status': 'Sync started for ' + site.name})

class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.filter(is_available=True)
    serializer_class = ProductSerializer
    filterset_fields = ['site', 'category', 'is_available']
    search_fields = ['name', 'description']

class ProductSyncLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ProductSyncLog.objects.all()
    serializer_class = ProductSyncLogSerializer
    filterset_fields = ['site', 'status']
