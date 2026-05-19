from django.contrib import admin
from .models import Driver, Shipment, ShipmentTracking, DeliveryAttempt

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ['name', 'vehicle_type', 'vehicle_plate', 'is_active']
    list_filter = ['vehicle_type', 'is_active']
    search_fields = ['name', 'phone', 'email']

class ShipmentTrackingInline(admin.TabularInline):
    model = ShipmentTracking
    extra = 0
    readonly_fields = ['timestamp']

class DeliveryAttemptInline(admin.TabularInline):
    model = DeliveryAttempt
    extra = 0
    readonly_fields = ['attempted_at']

@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ['tracking_number', 'order', 'driver', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['tracking_number', 'order__order_id']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [ShipmentTrackingInline, DeliveryAttemptInline]

@admin.register(ShipmentTracking)
class ShipmentTrackingAdmin(admin.ModelAdmin):
    list_display = ['shipment', 'status', 'timestamp']
    list_filter = ['status', 'timestamp']
    readonly_fields = ['timestamp']

@admin.register(DeliveryAttempt)
class DeliveryAttemptAdmin(admin.ModelAdmin):
    list_display = ['shipment', 'status', 'attempted_at']
    list_filter = ['status', 'attempted_at']
    readonly_fields = ['attempted_at']
