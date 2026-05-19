from rest_framework import serializers
from .models import Driver, Shipment, ShipmentTracking, DeliveryAttempt

class DriverSerializer(serializers.ModelSerializer):
    class Meta:
        model = Driver
        fields = [
            'id', 'name', 'phone', 'email', 'vehicle_type', 'vehicle_plate',
            'is_active', 'current_location_lat', 'current_location_lng', 'created_at'
        ]

class ShipmentTrackingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShipmentTracking
        fields = ['id', 'latitude', 'longitude', 'status', 'timestamp', 'notes']

class DeliveryAttemptSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeliveryAttempt
        fields = ['id', 'shipment', 'attempted_at', 'status', 'notes', 'proof_of_delivery', 'signature']

class ShipmentSerializer(serializers.ModelSerializer):
    driver_name = serializers.CharField(source='driver.name', read_only=True)
    order_id = serializers.CharField(source='order.order_id', read_only=True)
    tracking_history = ShipmentTrackingSerializer(many=True, read_only=True)

    class Meta:
        model = Shipment
        fields = [
            'id', 'order', 'order_id', 'driver', 'driver_name', 'tracking_number',
            'status', 'origin_address', 'destination_address', 'estimated_delivery',
            'actual_delivery', 'created_at', 'updated_at', 'tracking_history'
        ]
        read_only_fields = ['created_at', 'updated_at']
