from rest_framework import serializers
from .models import Warehouse, Inventory, InventoryLog, StockAlert

class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = [
            'id', 'name', 'location', 'address', 'latitude', 'longitude',
            'manager_name', 'manager_phone', 'is_active', 'created_at'
        ]

class InventoryLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = InventoryLog
        fields = ['id', 'inventory', 'action', 'quantity_change', 'reference_id', 'notes', 'created_at', 'created_by']

class InventorySerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    available_quantity = serializers.SerializerMethodField()
    needs_reorder = serializers.SerializerMethodField()
    logs = InventoryLogSerializer(many=True, read_only=True)

    class Meta:
        model = Inventory
        fields = [
            'id', 'product', 'product_name', 'warehouse', 'warehouse_name',
            'quantity_on_hand', 'quantity_reserved', 'reorder_point',
            'reorder_quantity', 'available_quantity', 'needs_reorder',
            'last_updated', 'logs'
        ]

    def get_available_quantity(self, obj):
        return obj.available_quantity

    def get_needs_reorder(self, obj):
        return obj.needs_reorder

class StockAlertSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='inventory.product.name', read_only=True)
    warehouse_name = serializers.CharField(source='inventory.warehouse.name', read_only=True)

    class Meta:
        model = StockAlert
        fields = [
            'id', 'inventory', 'product_name', 'warehouse_name', 'alert_type',
            'priority', 'is_active', 'created_at', 'acknowledged_at', 'acknowledged_by'
        ]
