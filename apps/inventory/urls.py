from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import WarehouseViewSet, InventoryViewSet, InventoryLogViewSet, StockAlertViewSet

router = DefaultRouter()
router.register(r'warehouses', WarehouseViewSet, basename='warehouse')
router.register(r'inventory', InventoryViewSet, basename='inventory')
router.register(r'logs', InventoryLogViewSet, basename='log')
router.register(r'alerts', StockAlertViewSet, basename='alert')

urlpatterns = [
    path('', include(router.urls)),
]
