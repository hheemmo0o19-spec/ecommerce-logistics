from django.contrib import admin
from .models import Warehouse, Inventory, InventoryLog, StockAlert

@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'manager_name', 'is_active']
    list_filter = ['location', 'is_active']
    search_fields = ['name', 'location']

class InventoryLogInline(admin.TabularInline):
    model = InventoryLog
    extra = 0
    readonly_fields = ['created_at']

@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ['product', 'warehouse', 'quantity_on_hand', 'available_quantity', 'needs_reorder']
    list_filter = ['warehouse', 'last_updated']
    search_fields = ['product__name', 'warehouse__name']
    readonly_fields = ['last_updated']
    inlines = [InventoryLogInline]

@admin.register(InventoryLog)
class InventoryLogAdmin(admin.ModelAdmin):
    list_display = ['inventory', 'action', 'quantity_change', 'created_at']
    list_filter = ['action', 'created_at']
    readonly_fields = ['created_at']

@admin.register(StockAlert)
class StockAlertAdmin(admin.ModelAdmin):
    list_display = ['inventory', 'alert_type', 'priority', 'is_active']
    list_filter = ['alert_type', 'priority', 'is_active']
    search_fields = ['inventory__product__name']
