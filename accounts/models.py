from django.db import models

# Create your models here.
class Createacccount(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    middle_name=models.CharField( max_length=100,blank=True)
    email=models.EmailField(unique=True)
    phone_number=models.CharField(  max_length=15,unique=True)

    def __str__(self):
        return self.first_name