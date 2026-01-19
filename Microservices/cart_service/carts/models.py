from django.db import models
import uuid

def generate_id():
    return str(uuid.uuid4())

class Cart(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=generate_id, editable=False)
    # Ở đây customer_id chỉ là string, không quan hệ database trực tiếp
    customer_id = models.CharField(max_length=36) 
    created_at = models.DateTimeField(auto_now_add=True)

class CartItem(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=generate_id, editable=False)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    # book_id chỉ là string tham chiếu sang Service Book
    book_id = models.CharField(max_length=36)
    quantity = models.IntegerField()