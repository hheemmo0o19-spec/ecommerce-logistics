from django.db import models
from apps.orders.models import Order
from datetime import datetime

class Driver(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    vehicle_type = models.CharField(max_length=50)  # truck, van, bike, etc.
    vehicle_plate = models.CharField(max_length=20, unique=True)
    is_active = models.BooleanField(default=True)
    current_location_lat = models.FloatField(null=True, blank=True)
    current_location_lng = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

class Shipment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('assigned', 'Assigned'),
        ('picked_up', 'Picked Up'),
        ('in_transit', 'In Transit'),
        ('arriving', 'Arriving Soon'),
        ('delivered', 'Delivered'),
        ('failed', 'Delivery Failed'),
    ]

    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='shipment')
    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True, blank=True, related_name='shipments')
    tracking_number = models.CharField(max_length=50, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    origin_address = models.TextField()
    destination_address = models.TextField()
    estimated_delivery = models.DateTimeField()
    actual_delivery = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['tracking_number']),
            models.Index(fields=['status']),
        ]

    def __str__(self):
        return f"Shipment {self.tracking_number}"

class ShipmentTracking(models.Model):
    shipment = models.ForeignKey(Shipment, on_delete=models.CASCADE, related_name='tracking_history')
    latitude = models.FloatField()
    longitude = models.FloatField()
    status = models.CharField(max_length=20)
    timestamp = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.shipment.tracking_number} - {self.timestamp}"

class DeliveryAttempt(models.Model):
    shipment = models.ForeignKey(Shipment, on_delete=models.CASCADE, related_name='delivery_attempts')
    attempted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50)  # success, failed, no_answer, etc.
    notes = models.TextField(blank=True)
    proof_of_delivery = models.ImageField(upload_to='proofs/', null=True, blank=True)
    signature = models.ImageField(upload_to='signatures/', null=True, blank=True)

    class Meta:
        ordering = ['-attempted_at']

    def __str__(self):
        return f"{self.shipment.tracking_number} - Attempt {self.id}"
