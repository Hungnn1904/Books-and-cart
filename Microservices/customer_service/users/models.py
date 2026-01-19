from django.db import models
import uuid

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