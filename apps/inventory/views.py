from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Warehouse, Inventory, InventoryLog, StockAlert
from .serializers import WarehouseSerializer, InventorySerializer, InventoryLogSerializer, StockAlertSerializer

class WarehouseViewSet(viewsets.ModelViewSet):
    queryset = Warehouse.objects.filter(is_active=True)
    serializer_class = WarehouseSerializer
    filterset_fields = ['location', 'is_active']
    search_fields = ['name', 'location']

class InventoryViewSet(viewsets.ModelViewSet):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer
    filterset_fields = ['warehouse', 'product']
    search_fields = ['product__name', 'warehouse__name']

    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        low_stock_items = Inventory.objects.filter(quantity_on_hand__lte=models.F('reorder_point'))
        serializer = self.get_serializer(low_stock_items, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def adjust(self, request, pk=None):
        inventory = self.get_object()
        quantity = request.data.get('quantity', 0)
        reason = request.data.get('reason', 'Manual adjustment')
        
        inventory.quantity_on_hand += quantity
        inventory.save()
        
        InventoryLog.objects.create(
            inventory=inventory,
            action='adjust',
            quantity_change=quantity,
            notes=reason
        )
        
        return Response({'status': 'Inventory adjusted'})

class InventoryLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = InventoryLog.objects.all()
    serializer_class = InventoryLogSerializer
    filterset_fields = ['inventory', 'action']

class StockAlertViewSet(viewsets.ModelViewSet):
    queryset = StockAlert.objects.filter(is_active=True)
    serializer_class = StockAlertSerializer
    filterset_fields = ['alert_type', 'priority']
