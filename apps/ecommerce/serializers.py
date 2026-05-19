from rest_framework import serializers
from .models import EcommerceSite, Product, ProductSyncLog

class ProductSerializer(serializers.ModelSerializer):
    site_name = serializers.CharField(source='site.name', read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'site', 'site_name', 'site_product_id', 'name', 'description',
            'price', 'currency', 'image_url', 'category', 'is_available', 'last_updated'
        ]

class EcommerceSiteSerializer(serializers.ModelSerializer):
    products_count = serializers.SerializerMethodField()

    class Meta:
        model = EcommerceSite
        fields = [
            'id', 'name', 'url', 'api_endpoint', 'category', 'is_active',
            'created_at', 'last_synced', 'products_count'
        ]
        read_only_fields = ['created_at', 'last_synced']

    def get_products_count(self, obj):
        return obj.products.count()

class ProductSyncLogSerializer(serializers.ModelSerializer):
    site_name = serializers.CharField(source='site.name', read_only=True)

    class Meta:
        model = ProductSyncLog
        fields = [
            'id', 'site', 'site_name', 'synced_at', 'products_added',
            'products_updated', 'products_removed', 'status', 'error_message'
        ]
        read_only_fields = ['synced_at']
