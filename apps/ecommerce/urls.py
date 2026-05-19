from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EcommerceSiteViewSet, ProductViewSet, ProductSyncLogViewSet

router = DefaultRouter()
router.register(r'sites', EcommerceSiteViewSet, basename='site')
router.register(r'products', ProductViewSet, basename='product')
router.register(r'sync-logs', ProductSyncLogViewSet, basename='sync-log')

urlpatterns = [
    path('', include(router.urls)),
]
