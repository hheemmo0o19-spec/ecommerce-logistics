from django.db import models
from apps.ecommerce.models import Product
from django.core.validators import MinValueValidator

class Warehouse(models.Model):
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)  # Gulf, Chad, etc.
    address = models.TextField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    manager_name = models.CharField(max_length=255)
    manager_phone = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.location})"

class Inventory(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='inventory')
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='inventory')
    quantity_on_hand = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    quantity_reserved = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    reorder_point = models.IntegerField(default=10, validators=[MinValueValidator(1)])
    reorder_quantity = models.IntegerField(default=50, validators=[MinValueValidator(1)])
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('product', 'warehouse')
        ordering = ['warehouse', 'product']
        indexes = [
            models.Index(fields=['product', 'warehouse']),
            models.Index(fields=['warehouse']),
        ]

    @property
    def available_quantity(self):
        return self.quantity_on_hand - self.quantity_reserved

    @property
    def needs_reorder(self):
        return self.available_quantity <= self.reorder_point

    def __str__(self):
        return f"{self.product.name} @ {self.warehouse.name}"

class InventoryLog(models.Model):
    ACTION_CHOICES = [
        ('add', 'Added'),
        ('remove', 'Removed'),
        ('adjust', 'Adjusted'),
        ('reserve', 'Reserved'),
        ('release', 'Released'),
        ('transfer', 'Transferred'),
    ]

    inventory = models.ForeignKey(Inventory, on_delete=models.CASCADE, related_name='logs')
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    quantity_change = models.IntegerField()
    reference_id = models.CharField(max_length=100, blank=True)  # order_id, transfer_id, etc.
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['inventory', 'action']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f"{self.inventory} - {self.action} {self.quantity_change}"

class StockAlert(models.Model):
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]

    inventory = models.OneToOneField(Inventory, on_delete=models.CASCADE, related_name='alert')
    alert_type = models.CharField(max_length=50)  # low_stock, overstock, etc.
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    acknowledged_at = models.DateTimeField(null=True, blank=True)
    acknowledged_by = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.inventory} - {self.alert_type} ({self.priority})"
