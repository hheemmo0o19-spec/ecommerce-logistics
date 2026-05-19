from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DriverViewSet, ShipmentViewSet, ShipmentTrackingViewSet, DeliveryAttemptViewSet

router = DefaultRouter()
router.register(r'drivers', DriverViewSet, basename='driver')
router.register(r'shipments', ShipmentViewSet, basename='shipment')
router.register(r'tracking', ShipmentTrackingViewSet, basename='tracking')
router.register(r'delivery-attempts', DeliveryAttemptViewSet, basename='delivery-attempt')

urlpatterns = [
    path('', include(router.urls)),
]
