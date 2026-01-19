from django.db import models
import uuid

def generate_id():
    return str(uuid.uuid4())

class Book(models.Model):
    id = models.CharField(primary_key=True, max_length=36, default=generate_id, editable=False)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    price = models.FloatField()
    stock = models.IntegerField()

    def __str__(self):
        return self.title