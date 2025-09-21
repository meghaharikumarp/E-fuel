from django.db import models
from django.contrib.auth.models import User
import uuid

class PasswordReset(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    reset_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    created_when = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Password reset for {self.user.username} at {self.created_when}"

class PetrolPump(models.Model):
    name = models.CharField(max_length=100)

class Inventory(models.Model):
    pump = models.ForeignKey(PetrolPump, on_delete=models.CASCADE, related_name='inventories')
    fuel_type = models.CharField(max_length=100)
    quantity = models.FloatField(default=0)

    def __str__(self):
        return f"{self.pump.name} - {self.fuel_type} ({self.quantity} L)"

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    latitude = models.DecimalField(max_digits=10, decimal_places=8, null=True, blank=True)
    longitude = models.DecimalField(max_digits=11, decimal_places=8, null=True, blank=True)
    fuel_type = models.CharField(max_length=100)
    quantity = models.FloatField(default=0)
    price_per_litre = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=12, decimal_places=2)
    phone = models.CharField(max_length=20)
    selected_pump = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default='pending')
    ordered_at = models.DateTimeField(auto_now_add=True)
class Payment(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments', null=True, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=20)
    date = models.DateTimeField(auto_now_add=True) 
class Agent(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    petrol_pump = models.ForeignKey(PetrolPump, on_delete=models.CASCADE)