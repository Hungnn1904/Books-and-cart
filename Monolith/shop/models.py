from django.db import models
import uuid

# Đưa hàm sinh ID ra ngoài class để Django có thể serialize
def generate_id():
    return str(uuid.uuid4())

class Customer(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=generate_id, editable=False)
    userName = models.CharField(max_length=100)
    password = models.CharField(max_length=128)
    phoneNumber = models.CharField(max_length=20)
    dob = models.DateField()

    def __str__(self):
        return self.userName

class Book(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=generate_id, editable=False)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    price = models.FloatField()
    stock = models.IntegerField()

    def __str__(self):
        return self.title

class Cart(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=generate_id, editable=False)
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class CartItem(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=generate_id, editable=False)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.IntegerField()