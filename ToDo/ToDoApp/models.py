from django.db import models


# Create your models here.

class Reminder(models.Model):
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    date=models.DateField()
    image=models.ImageField(upload_to='todoimages',null=True)
    status=models.CharField(max_length=100,default="pending")
