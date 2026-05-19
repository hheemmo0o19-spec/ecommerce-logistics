from django.contrib import admin
from .models import EcommerceSite, Product, ProductSyncLog

@admin.register(EcommerceSite)
class EcommerceSiteAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'is_active', 'last_synced']
    list_filter = ['is_active', 'category', 'created_at']
    search_fields = ['name', 'url']
    readonly_fields = ['created_at', 'last_synced']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'site', 'price', 'category', 'is_available']
    list_filter = ['site', 'category', 'is_available', 'last_updated']
    search_fields = ['name', 'site_product_id']
    readonly_fields = ['last_updated']

@admin.register(ProductSyncLog)
class ProductSyncLogAdmin(admin.ModelAdmin):
    list_display = ['site', 'synced_at', 'status', 'products_added']
    list_filter = ['status', 'synced_at']
    readonly_fields = ['synced_at']
