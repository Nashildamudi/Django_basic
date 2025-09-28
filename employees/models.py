from django.db import models

# Create your models here.
class Employee(models.Model):
    First_name = models.CharField(max_length=25)
    Last_name = models.CharField(max_length=25)
    photo = models.ImageField(upload_to='images')
    designation = models.CharField(max_length=25)
    email_address = models.EmailField(max_length=25, unique=True)
    phone_nummber = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)

    def __str__(self):
       return self.First_name
