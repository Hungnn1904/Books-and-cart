from django.db import models
import uuid

def generate_id():
    return str(uuid.uuid4())

class CustomerModel(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=generate_id, editable=False)
    userName = models.CharField(max_length=100)
    password = models.CharField(max_length=128)
    phoneNumber = models.CharField(max_length=20)
    dob = models.DateField()

    class Meta:
        db_table = "shop_customer" # Đặt tên bảng rõ ràng

class BookModel(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=generate_id, editable=False)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    price = models.FloatField()
    stock = models.IntegerField()

    class Meta:
        db_table = "shop_book"

class CartModel(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=generate_id, editable=False)
    customer = models.OneToOneField(CustomerModel, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = "shop_cart"

class CartItemModel(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=generate_id, editable=False)
    cart = models.ForeignKey(CartModel, on_delete=models.CASCADE, related_name="items")
    book = models.ForeignKey(BookModel, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    class Meta:
        db_table = "shop_cart_item"