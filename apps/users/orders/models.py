from django.db import models
from apps.users.models import CustomUser
from apps.products.models import Product

class Order(models.Model):
    STATUS_CHOICES =(
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    )
    buyer = models.ForeignKey(CustomUser, on_delete=model.CASCADE, related_name='orders')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES,default='pending')
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    shipping_address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def__str__(self):
        return f"Order #{self.id} by {self.buyer.email}"
    
    def calculate_total(self):
        self.total_price = sum(item.subtotal for item in self.items.all())
        self.save()
        
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='item')
    product = models.        