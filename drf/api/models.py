from django.db import models

# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    phno = models.IntegerField()