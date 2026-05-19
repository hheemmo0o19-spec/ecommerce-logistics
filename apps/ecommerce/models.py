from django.db import models
from django.core.validators import URLValidator
from datetime import datetime

class EcommerceSite(models.Model):
    name = models.CharField(max_length=255, unique=True)
    url = models.URLField(validators=[URLValidator()])
    api_endpoint = models.URLField(blank=True)
    api_key = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    category = models.CharField(max_length=100, blank=True)  # amazon, ebay, local, etc.
    created_at = models.DateTimeField(auto_now_add=True)
    last_synced = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['is_active']),
        ]

    def __str__(self):
        return self.name

class Product(models.Model):
    site = models.ForeignKey(EcommerceSite, on_delete=models.CASCADE, related_name='products')
    site_product_id = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default='USD')
    image_url = models.URLField(blank=True)
    category = models.CharField(max_length=100, blank=True)
    is_available = models.BooleanField(default=True)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-last_updated']
        indexes = [
            models.Index(fields=['site', 'site_product_id']),
            models.Index(fields=['name']),
            models.Index(fields=['is_available']),
        ]

    def __str__(self):
        return f"{self.name} ({self.site.name})"

class ProductSyncLog(models.Model):
    site = models.ForeignKey(EcommerceSite, on_delete=models.CASCADE, related_name='sync_logs')
    synced_at = models.DateTimeField(auto_now_add=True)
    products_added = models.IntegerField(default=0)
    products_updated = models.IntegerField(default=0)
    products_removed = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=[('success', 'Success'), ('failed', 'Failed')])
    error_message = models.TextField(blank=True)

    class Meta:
        ordering = ['-synced_at']

    def __str__(self):
        return f"{self.site.name} - {self.synced_at}"
