from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Driver, Shipment, ShipmentTracking, DeliveryAttempt
from .serializers import (
    DriverSerializer, ShipmentSerializer, ShipmentTrackingSerializer, DeliveryAttemptSerializer
)

class DriverViewSet(viewsets.ModelViewSet):
    queryset = Driver.objects.filter(is_active=True)
    serializer_class = DriverSerializer
    filterset_fields = ['vehicle_type', 'is_active']
    search_fields = ['name', 'phone', 'email']

class ShipmentViewSet(viewsets.ModelViewSet):
    queryset = Shipment.objects.all()
    serializer_class = ShipmentSerializer
    filterset_fields = ['status', 'driver']
    search_fields = ['tracking_number', 'order__order_id']

    @action(detail=True, methods=['get'])
    def track(self, request, pk=None):
        shipment = self.get_object()
        tracking = shipment.tracking_history.all()
        serializer = ShipmentTrackingSerializer(tracking, many=True)
        return Response({
            'tracking_number': shipment.tracking_number,
            'status': shipment.status,
            'current_location': {
                'latitude': tracking.first().latitude if tracking.exists() else None,
                'longitude': tracking.first().longitude if tracking.exists() else None,
            },
            'estimated_delivery': shipment.estimated_delivery,
            'tracking_history': serializer.data
        })

class ShipmentTrackingViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ShipmentTracking.objects.all()
    serializer_class = ShipmentTrackingSerializer

class DeliveryAttemptViewSet(viewsets.ModelViewSet):
    queryset = DeliveryAttempt.objects.all()
    serializer_class = DeliveryAttemptSerializer
    filterset_fields = ['shipment', 'status']
